import math
import time

import matplotlib.pyplot as plt
import numpy as np


EPSILON = 0.0001
BACKGROUND_BOTTOM = np.array([1.0, 1.0, 1.0])
BACKGROUND_TOP = np.array([0.5, 0.7, 1.0])


def normalize(v):
    length = np.linalg.norm(v)

    if length == 0:
        return v

    return v / length


class Ray:
    def __init__(self, origin, direction):
        self.origin = np.array(origin, dtype=float)
        self.direction = normalize(np.array(direction, dtype=float))

    def getPoint(self, t):
        return self.origin + t * self.direction


class Quadric:
    def __init__(self, qMatrix, bVector, cValue, color, name):
        self.qMatrix = np.array(qMatrix, dtype=float)
        self.bVector = np.array(bVector, dtype=float)
        self.cValue = cValue
        self.color = np.array(color, dtype=float)
        self.name = name

    def getIntersection(self, ray, minT=EPSILON, maxT=float("inf")):
        origin = ray.origin
        direction = ray.direction

        A = direction @ self.qMatrix @ direction
        B = (
            2 * direction @ self.qMatrix @ origin
            + self.bVector @ direction
        )
        C = (
            origin @ self.qMatrix @ origin
            + self.bVector @ origin
            + self.cValue
        )

        possibleT = []

        if abs(A) < 0.000000000001:
            if abs(B) < 0.000000000001:
                return None

            t = -C / B

            if t > minT and t < maxT:
                possibleT.append(t)

        else:
            discriminant = B * B - 4 * A * C

            if discriminant < 0:
                return None

            if discriminant == 0:
                t = -B / (2 * A)

                if t > minT and t < maxT:
                    possibleT.append(t)
            else:
                sqrtValue = math.sqrt(discriminant)

                t1 = (-B - sqrtValue) / (2 * A)
                t2 = (-B + sqrtValue) / (2 * A)

                if t1 > minT and t1 < maxT:
                    possibleT.append(t1)

                if t2 > minT and t2 < maxT:
                    possibleT.append(t2)

        if len(possibleT) == 0:
            return None

        t = min(possibleT)
        point = ray.getPoint(t)

        gradient = 2 * self.qMatrix @ point + self.bVector
        normal = normalize(gradient)

        if normal @ ray.direction > 0:
            normal = -normal

        return t, point, normal, self


class Camera:
    def __init__(self, position, target, up, fieldOfView, aspectRatio):
        self.position = np.array(position, dtype=float)

        target = np.array(target, dtype=float)
        up = np.array(up, dtype=float)

        viewportHeight = 2 * math.tan(
            math.radians(fieldOfView) / 2
        )
        viewportWidth = aspectRatio * viewportHeight

        cameraBack = normalize(self.position - target)
        cameraRight = normalize(np.cross(up, cameraBack))
        cameraUp = np.cross(cameraBack, cameraRight)

        self.horizontal = viewportWidth * cameraRight
        self.vertical = viewportHeight * cameraUp

        self.lowerLeft = (
            self.position
            - self.horizontal / 2
            - self.vertical / 2
            - cameraBack
        )

    def createRay(self, u, v):
        viewportPoint = (
            self.lowerLeft
            + u * self.horizontal
            + v * self.vertical
        )

        direction = viewportPoint - self.position

        return Ray(self.position, direction)


class Scene:
    def __init__(self, objects, lightPosition):
        self.objects = objects
        self.lightPosition = np.array(lightPosition, dtype=float)

    def getClosestHit(self, ray):
        closestHit = None
        closestT = float("inf")

        for object in self.objects:
            hit = object.getIntersection(ray, EPSILON, closestT)

            if hit is not None:
                closestHit = hit
                closestT = hit[0]

        return closestHit

    def checkShadow(self, point, normal):
        lightVector = self.lightPosition - point
        lightDistance = np.linalg.norm(lightVector)

        shadowOrigin = point + normal * EPSILON
        shadowRay = Ray(shadowOrigin, lightVector)

        for object in self.objects:
            shadowHit = object.getIntersection(
                shadowRay,
                EPSILON,
                lightDistance
            )

            if shadowHit is not None:
                return True

        return False

    def traceRay(self, ray):
        hit = self.getClosestHit(ray)

        if hit is None:
            t = 0.5 * (ray.direction[1] + 1.0)

            return (
                (1.0 - t) * BACKGROUND_BOTTOM
                + t * BACKGROUND_TOP
            )

        hitT = hit[0]
        hitPoint = hit[1]
        hitNormal = hit[2]
        hitObject = hit[3]

        ambient = 0.1 * hitObject.color

        if self.checkShadow(hitPoint, hitNormal):
            return ambient

        lightDirection = normalize(
            self.lightPosition - hitPoint
        )

        diffuse = max(
            0.0,
            hitNormal @ lightDirection
        )

        color = ambient + diffuse * hitObject.color

        return np.clip(color, 0.0, 1.0)


def createSphere(center, radius, color, name):
    center = np.array(center, dtype=float)

    qMatrix = np.eye(3)
    bVector = -2 * center
    cValue = center @ center - radius * radius

    return Quadric(
        qMatrix,
        bVector,
        cValue,
        color,
        name
    )


def createEllipsoid(center, axes, color, name):
    center = np.array(center, dtype=float)
    axes = np.array(axes, dtype=float)

    qMatrix = np.diag(1 / (axes * axes))
    bVector = -2 * qMatrix @ center
    cValue = center @ qMatrix @ center - 1

    return Quadric(
        qMatrix,
        bVector,
        cValue,
        color,
        name
    )


def createCylinder(pointOnAxis, axisDirection, radius, color, name):
    pointOnAxis = np.array(pointOnAxis, dtype=float)
    axisDirection = normalize(
        np.array(axisDirection, dtype=float)
    )

    projectionMatrix = (
        np.eye(3)
        - np.outer(axisDirection, axisDirection)
    )

    qMatrix = projectionMatrix
    bVector = -2 * projectionMatrix @ pointOnAxis
    cValue = (
        pointOnAxis
        @ projectionMatrix
        @ pointOnAxis
        - radius * radius
    )

    return Quadric(
        qMatrix,
        bVector,
        cValue,
        color,
        name
    )


def createScene():
    objects = []

    floor = createSphere(
        [0.0, -20.25, 0.0],
        20.0,
        [0.5, 0.5, 0.5],
        "Floor"
    )
    objects.append(floor)

    blueSphere = createSphere(
        [-0.9, 0.0, -1.2],
        0.6,
        [0.2, 0.4, 0.9],
        "Blue Sphere"
    )
    objects.append(blueSphere)

    redEllipsoid = createEllipsoid(
        [0.7, 0.1, -1.7],
        [0.45, 0.75, 0.45],
        [0.9, 0.25, 0.15],
        "Red Ellipsoid"
    )
    objects.append(redEllipsoid)

    greenCylinder = createCylinder(
        [2.0, -0.4, -1.0],
        [0.3, 1.0, 0.15],
        0.28,
        [0.2, 0.8, 0.35],
        "Tilted Cylinder"
    )
    objects.append(greenCylinder)

    return Scene(
        objects,
        [3.0, 5.0, 2.0]
    )


def render(scene, camera, width, height):
    image = np.zeros(
        (height, width, 3),
        dtype=float
    )

    for y in range(height):
        v = y / (height - 1)

        for x in range(width):
            u = x / (width - 1)

            ray = camera.createRay(u, v)
            color = scene.traceRay(ray)

            image[y, x] = color

        if y % 20 == 0:
            progress = y / height * 100
            print(
                "Fortschritt:",
                round(progress, 1),
                "Prozent"
            )

    return image


def testSphere():
    sphere = createSphere(
        [0.0, 0.0, 0.0],
        1.0,
        [1.0, 1.0, 1.0],
        "Test Sphere"
    )

    ray = Ray(
        [0.0, 0.0, 3.0],
        [0.0, 0.0, -1.0]
    )

    hit = sphere.getIntersection(ray)

    if hit is None:
        print("Kugeltest fehlgeschlagen")
        return

    if abs(hit[0] - 2.0) > 0.000001:
        print("Kugeltest fehlgeschlagen: t ist falsch")
        return

    print("Kugeltest erfolgreich")


def testCylinder():
    cylinder = createCylinder(
        [0.0, 0.0, 0.0],
        [0.0, 1.0, 0.0],
        1.0,
        [1.0, 1.0, 1.0],
        "Test Cylinder"
    )

    ray = Ray(
        [3.0, 0.0, 0.0],
        [-1.0, 0.0, 0.0]
    )

    hit = cylinder.getIntersection(ray)

    if hit is None:
        print("Zylindertest fehlgeschlagen")
        return

    if abs(hit[0] - 2.0) > 0.000001:
        print("Zylindertest fehlgeschlagen: t ist falsch")
        return

    print("Zylindertest erfolgreich")


def main():
    width = 400
    height = 225

    testSphere()
    testCylinder()

    camera = Camera(
        [0.0, 0.8, 3.5],
        [0.3, 0.0, -1.0],
        [0.0, 1.0, 0.0],
        42.0,
        width / height
    )

    scene = createScene()

    print("Rendering gestartet")
    startTime = time.perf_counter()

    image = render(
        scene,
        camera,
        width,
        height
    )

    renderTime = time.perf_counter() - startTime

    image = np.flipud(image)

    outputPath = "raytracer_quadrics.png"

    plt.imsave(
        outputPath,
        np.clip(image, 0.0, 1.0)
    )

    print("Bild gespeichert:", outputPath)
    print(
        "Renderzeit:",
        round(renderTime, 2),
        "Sekunden"
    )


if __name__ == "__main__":
    main()