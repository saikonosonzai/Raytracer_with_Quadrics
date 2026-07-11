import math
import time

import matplotlib.pyplot as plt
import numpy as np


EPSILON = 0.0001
CALCULATION_EPSILON = 0.000000000001
BACKGROUND_BOTTOM = np.array([1.0, 1.0, 1.0])
BACKGROUND_TOP = np.array([0.5, 0.7, 1.0])


def normalize(vector):
    length = np.linalg.norm(vector)

    if length == 0:
        return vector

    return vector / length


class Ray:
    def __init__(self, origin, direction):
        self.origin = np.array(origin, dtype=float)
        self.direction = normalize(np.array(direction, dtype=float))

    def point_at(self, distance):
        return self.origin + distance * self.direction


class Quadric:
    def __init__(
        self,
        quadratic_matrix,
        linear_vector,
        constant_value,
        color,
        name,
    ):
        self.quadratic_matrix = np.array(quadratic_matrix, dtype=float)
        self.linear_vector = np.array(linear_vector, dtype=float)
        self.constant_value = constant_value
        self.color = np.array(color, dtype=float)
        self.name = name

    def intersect(self, ray, minimum_distance=EPSILON, maximum_distance=float("inf")):
        origin = ray.origin
        direction = ray.direction

        coefficient_a = (
            direction
            @ self.quadratic_matrix
            @ direction
        )

        coefficient_b = (
            2
            * direction
            @ self.quadratic_matrix
            @ origin
            + self.linear_vector
            @ direction
        )

        coefficient_c = (
            origin
            @ self.quadratic_matrix
            @ origin
            + self.linear_vector
            @ origin
            + self.constant_value
        )

        possible_distances = self._calculate_possible_distances(
            coefficient_a,
            coefficient_b,
            coefficient_c,
            minimum_distance,
            maximum_distance,
        )

        if not possible_distances:
            return None

        hit_distance = min(possible_distances)
        hit_point = ray.point_at(hit_distance)
        hit_normal = self._calculate_normal(hit_point, ray.direction)

        return hit_distance, hit_point, hit_normal, self

    def _calculate_possible_distances(
        self,
        coefficient_a,
        coefficient_b,
        coefficient_c,
        minimum_distance,
        maximum_distance,
    ):
        possible_distances = []

        if abs(coefficient_a) < CALCULATION_EPSILON:
            self._add_linear_solution(
                possible_distances,
                coefficient_b,
                coefficient_c,
                minimum_distance,
                maximum_distance,
            )
        else:
            self._add_quadratic_solutions(
                possible_distances,
                coefficient_a,
                coefficient_b,
                coefficient_c,
                minimum_distance,
                maximum_distance,
            )

        return possible_distances

    def _add_linear_solution(
        self,
        possible_distances,
        coefficient_b,
        coefficient_c,
        minimum_distance,
        maximum_distance,
    ):
        if abs(coefficient_b) < CALCULATION_EPSILON:
            return

        distance = -coefficient_c / coefficient_b

        if minimum_distance < distance < maximum_distance:
            possible_distances.append(distance)

    def _add_quadratic_solutions(
        self,
        possible_distances,
        coefficient_a,
        coefficient_b,
        coefficient_c,
        minimum_distance,
        maximum_distance,
    ):
        discriminant = (
            coefficient_b * coefficient_b
            - 4 * coefficient_a * coefficient_c
        )

        if discriminant < 0:
            return

        if discriminant == 0:
            distance = -coefficient_b / (2 * coefficient_a)

            if minimum_distance < distance < maximum_distance:
                possible_distances.append(distance)

            return

        square_root = math.sqrt(discriminant)

        first_distance = (
            -coefficient_b - square_root
        ) / (2 * coefficient_a)

        second_distance = (
            -coefficient_b + square_root
        ) / (2 * coefficient_a)

        if minimum_distance < first_distance < maximum_distance:
            possible_distances.append(first_distance)

        if minimum_distance < second_distance < maximum_distance:
            possible_distances.append(second_distance)

    def _calculate_normal(self, point, ray_direction):
        gradient = (
            2 * self.quadratic_matrix @ point
            + self.linear_vector
        )

        normal = normalize(gradient)

        if normal @ ray_direction > 0:
            normal = -normal

        return normal


class Camera:
    def __init__(
        self,
        position,
        target,
        up_direction,
        field_of_view,
        aspect_ratio,
    ):
        self.position = np.array(position, dtype=float)

        target = np.array(target, dtype=float)
        up_direction = np.array(up_direction, dtype=float)

        viewport_height = 2 * math.tan(
            math.radians(field_of_view) / 2
        )
        viewport_width = aspect_ratio * viewport_height

        camera_backward = normalize(self.position - target)
        camera_right = normalize(
            np.cross(up_direction, camera_backward)
        )
        camera_up = np.cross(camera_backward, camera_right)

        self.horizontal = viewport_width * camera_right
        self.vertical = viewport_height * camera_up

        self.lower_left_corner = (
            self.position
            - self.horizontal / 2
            - self.vertical / 2
            - camera_backward
        )

    def create_ray(self, horizontal_position, vertical_position):
        viewport_point = (
            self.lower_left_corner
            + horizontal_position * self.horizontal
            + vertical_position * self.vertical
        )

        direction = viewport_point - self.position

        return Ray(self.position, direction)


class Scene:
    def __init__(self, objects, light_position):
        self.objects = objects
        self.light_position = np.array(light_position, dtype=float)

    def find_closest_hit(self, ray):
        closest_hit = None
        closest_distance = float("inf")

        for scene_object in self.objects:
            hit = scene_object.intersect(
                ray,
                EPSILON,
                closest_distance,
            )

            if hit is not None:
                closest_hit = hit
                closest_distance = hit[0]

        return closest_hit

    def is_in_shadow(self, point, normal):
        vector_to_light = self.light_position - point
        distance_to_light = np.linalg.norm(vector_to_light)

        shadow_origin = point + normal * EPSILON
        shadow_ray = Ray(shadow_origin, vector_to_light)

        for scene_object in self.objects:
            shadow_hit = scene_object.intersect(
                shadow_ray,
                EPSILON,
                distance_to_light,
            )

            if shadow_hit is not None:
                return True

        return False

    def trace_ray(self, ray):
        hit = self.find_closest_hit(ray)

        if hit is None:
            return self._calculate_background_color(ray)

        hit_point = hit[1]
        hit_normal = hit[2]
        hit_object = hit[3]

        ambient_color = 0.1 * hit_object.color

        if self.is_in_shadow(hit_point, hit_normal):
            return ambient_color

        light_direction = normalize(
            self.light_position - hit_point
        )

        diffuse_strength = max(
            0.0,
            hit_normal @ light_direction,
        )

        color = (
            ambient_color
            + diffuse_strength * hit_object.color
        )

        return np.clip(color, 0.0, 1.0)

    def _calculate_background_color(self, ray):
        blend_factor = 0.5 * (ray.direction[1] + 1.0)

        return (
            (1.0 - blend_factor) * BACKGROUND_BOTTOM
            + blend_factor * BACKGROUND_TOP
        )


def create_sphere(center, radius, color, name):
    center = np.array(center, dtype=float)

    quadratic_matrix = np.eye(3)
    linear_vector = -2 * center
    constant_value = center @ center - radius * radius

    return Quadric(
        quadratic_matrix,
        linear_vector,
        constant_value,
        color,
        name,
    )


def create_ellipsoid(center, axes, color, name):
    center = np.array(center, dtype=float)
    axes = np.array(axes, dtype=float)

    quadratic_matrix = np.diag(1 / (axes * axes))
    linear_vector = -2 * quadratic_matrix @ center
    constant_value = (
        center
        @ quadratic_matrix
        @ center
        - 1
    )

    return Quadric(
        quadratic_matrix,
        linear_vector,
        constant_value,
        color,
        name,
    )


def create_cylinder(
    point_on_axis,
    axis_direction,
    radius,
    color,
    name,
):
    point_on_axis = np.array(point_on_axis, dtype=float)
    axis_direction = normalize(
        np.array(axis_direction, dtype=float)
    )

    projection_matrix = (
        np.eye(3)
        - np.outer(axis_direction, axis_direction)
    )

    quadratic_matrix = projection_matrix
    linear_vector = -2 * projection_matrix @ point_on_axis
    constant_value = (
        point_on_axis
        @ projection_matrix
        @ point_on_axis
        - radius * radius
    )

    return Quadric(
        quadratic_matrix,
        linear_vector,
        constant_value,
        color,
        name,
    )


def create_scene():
    objects = [
        create_sphere(
            [0.0, -20.25, 0.0],
            20.0,
            [0.5, 0.5, 0.5],
            "Floor",
        ),
        create_sphere(
            [-0.9, 0.0, -1.2],
            0.6,
            [0.2, 0.4, 0.9],
            "Blue Sphere",
        ),
        create_ellipsoid(
            [0.7, 0.1, -1.7],
            [0.45, 0.75, 0.45],
            [0.9, 0.25, 0.15],
            "Red Ellipsoid",
        ),
        create_cylinder(
            [2.0, -0.4, -1.0],
            [0.3, 1.0, 0.15],
            0.28,
            [0.2, 0.8, 0.35],
            "Tilted Cylinder",
        ),
    ]

    return Scene(
        objects,
        [3.0, 5.0, 2.0],
    )


def render_image(scene, camera, width, height):
    image = np.zeros(
        (height, width, 3),
        dtype=float,
    )

    for pixel_y in range(height):
        vertical_position = pixel_y / (height - 1)

        for pixel_x in range(width):
            horizontal_position = pixel_x / (width - 1)

            ray = camera.create_ray(
                horizontal_position,
                vertical_position,
            )

            image[pixel_y, pixel_x] = scene.trace_ray(ray)

        print_render_progress(pixel_y, height)

    return image


def print_render_progress(current_row, image_height):
    if current_row % 20 != 0:
        return

    progress = current_row / image_height * 100

    print(
        "Fortschritt:",
        round(progress, 1),
        "Prozent",
    )


def run_sphere_test():
    sphere = create_sphere(
        [0.0, 0.0, 0.0],
        1.0,
        [1.0, 1.0, 1.0],
        "Test Sphere",
    )

    ray = Ray(
        [0.0, 0.0, 3.0],
        [0.0, 0.0, -1.0],
    )

    hit = sphere.intersect(ray)

    if hit is None:
        print("Kugeltest fehlgeschlagen")
        return

    if abs(hit[0] - 2.0) > 0.000001:
        print("Kugeltest fehlgeschlagen: t ist falsch")
        return

    print("Kugeltest erfolgreich")


def run_cylinder_test():
    cylinder = create_cylinder(
        [0.0, 0.0, 0.0],
        [0.0, 1.0, 0.0],
        1.0,
        [1.0, 1.0, 1.0],
        "Test Cylinder",
    )

    ray = Ray(
        [3.0, 0.0, 0.0],
        [-1.0, 0.0, 0.0],
    )

    hit = cylinder.intersect(ray)

    if hit is None:
        print("Zylindertest fehlgeschlagen")
        return

    if abs(hit[0] - 2.0) > 0.000001:
        print("Zylindertest fehlgeschlagen: t ist falsch")
        return

    print("Zylindertest erfolgreich")


def create_camera(width, height):
    return Camera(
        [0.0, 0.8, 3.5],
        [0.3, 0.0, -1.0],
        [0.0, 1.0, 0.0],
        42.0,
        width / height,
    )


def save_image(image, output_path):
    flipped_image = np.flipud(image)

    plt.imsave(
        output_path,
        np.clip(flipped_image, 0.0, 1.0),
    )


def main():
    image_width = 400
    image_height = 225
    output_path = "raytracer_quadrics.png"

    run_sphere_test()
    run_cylinder_test()

    camera = create_camera(image_width, image_height)
    scene = create_scene()

    print("Rendering gestartet")
    start_time = time.perf_counter()

    image = render_image(
        scene,
        camera,
        image_width,
        image_height,
    )

    render_time = time.perf_counter() - start_time

    save_image(image, output_path)

    print("Bild gespeichert:", output_path)
    print(
        "Renderzeit:",
        round(render_time, 2),
        "Sekunden",
    )


if __name__ == "__main__":
    main()