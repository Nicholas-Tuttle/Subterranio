import json
import os
import argparse
from pathlib import Path
import shutil
import time
from PIL import Image
import subprocess

def best_grid(image_count):
    best = None
    best_score = float("inf")

    for cols in range(1, image_count):
        if image_count % cols != 0:
            continue
        rows = image_count // cols
        score = abs(1 - (cols / rows))
        if score < best_score:
            best_score = score
            best = (cols, rows)

    if best is None:
        return image_count, 1

    return best

def create_texture_atlas(image_folder, output_path):
    absolute_directory_path = os.path.join(os.getcwd(), Path(image_folder))
    print(f"Finding images at {absolute_directory_path}")
    image_files = sorted(Path(absolute_directory_path).glob("*.png"))
    print(f"Combining images:")
    for image in image_files:
        print(f"  {image.name}")

    if not image_files:
        print("No images found, skipping")
        return (None, None, None, None, None, None, None)

    # Load all images
    images = [Image.open(path).convert("RGBA") for path in image_files]

    # Verify all images are the same size
    tile_width, tile_height = images[0].size

    for img in images:
        if img.size != (tile_width, tile_height):
            print("All images must be the same size!")
            print(f"Expected {(tile_width, tile_height)}, got {img.size} for image {img}")

    num_images = len(images)
    cols, rows = best_grid(num_images)
    atlas_width = cols * tile_width
    atlas_height = rows * tile_height
    print(f"Creating atlas: {cols} columns x {rows} rows. Atlas size: {atlas_width} x {atlas_height}")
    atlas = Image.new("RGBA", (atlas_width, atlas_height))

    # Paste images in order, left-to-right, top-to-bottom
    for index, img in enumerate(images):
        col = index % cols
        row = index // cols

        x = col * tile_width
        y = row * tile_height

        atlas.paste(img, (x, y))

    atlas.save(output_path)
    print(f"Saved images to sprite sheet: {output_path}")

    return (len(images), rows, cols, atlas_width, atlas_height, tile_width, tile_height)

def create_lua_sprite_sheet_info_file(
        output_image_path,
        output_lua_info_path, 
        atlas_image_count, 
        lines_per_file, 
        line_length, 
        atlas_width, 
        atlas_height,
        tile_width, 
        tile_height
    ):
    with open(output_lua_info_path, "w") as lua_file:
        lua_file.write(f"""return {{
    path = "{output_image_path}",
    frame_count = {atlas_image_count},
    lines_per_file = {lines_per_file},
    line_length = {line_length},
    image_width = {atlas_width},
    image_height = {atlas_height},
    tile_width = {tile_width},
    tile_height = {tile_height}
}}
""")
        print(f"Created Lua file info at location {os.path.abspath(output_lua_info_path)}")

def create_image_files(image_folder, output_folder, output_image_base_name):
    absolute_directory_path = os.path.join(os.getcwd(), Path(image_folder))
    print(f"Finding images at {absolute_directory_path}")
    image_files = sorted(Path(absolute_directory_path).glob("*.png"))
    output_image_files = []
    image_index = 0
    for image in image_files:
        output_image_path = os.path.join(output_folder, f"{output_image_base_name}-{image_index}.png")
        shutil.copy(image, output_image_path)
        output_image_files.append(output_image_path)
        image_index += 1
    
    # Load all images
    images = [Image.open(path).convert("RGBA") for path in image_files]
    image_sizes = [img.size for img in images]

    return (output_image_files, image_sizes)

def create_lua_images_info_file(output_image_files, image_sizes, output_lua_info_path):
    output_image_info = []
    for index, image_path in enumerate(output_image_files):
        image_path = image_path.replace("\\", "/")
        output_image_info.append((image_path, image_sizes[index]))

    with open(output_lua_info_path, "w") as lua_file:
        lua_file.write(f"""return {{""")
        for image_info in output_image_info:
            lua_file.write(f"""
    {{
        path = "{image_info[0]}",
        image_width = {image_info[1][0]},
        image_height = {image_info[1][1]}
    }},""")
        lua_file.write(f"""
}}""")

def main(blend_file_path, combine_images):
    blend_file_folder = Path(blend_file_path).parent
    ## TODO: Make this path configurable
    blender_path = Path("""C:\\Program Files\\Blender Foundation\\Blender 5.1\\blender.exe""")
    if not os.path.exists(blender_path):
        print(f"Blender path does not exist: {blender_path}")
        return
    
    if not os.path.exists(blend_file_path):
        print(f"Blend file path does not exist: {blend_file_path}")
        return

    frame_count_command = subprocess.run([blender_path, "-b", blend_file_path, "--python-expr", """import bpy; s = bpy.context.scene; print(f'{{"start": {s.frame_start}, "end": {s.frame_end}}}')"""], capture_output=True, text=True)
    frame_count_info = None
    for line in frame_count_command.stdout.splitlines():
        if """{"start": """ in line and """"end": """ in line and "}" in line:
            frame_count_info = json.loads(line.strip())
            break

    if frame_count_info is None or frame_count_info["start"] is None or frame_count_info["end"] is None:
        print("Could not determine frame count info from blender output")
        return

    result = None
    image_folder_name = "images"
    single_frame = frame_count_info["start"] - frame_count_info["end"] == 0
    if single_frame:
        result = subprocess.run([blender_path, "-b", blend_file_path, "-o", f"""//{image_folder_name}/{blend_file_path.stem}""", "-F", "PNG", "-f", "1"], shell=True)
        print(f"Blender render command result return code: {str(result.returncode)}")
        images_folder = os.path.join(blend_file_folder, image_folder_name)

        blender_output_image_path = os.path.join(blend_file_folder, image_folder_name, f"{blend_file_path.stem}0001.png")
        image_created = False
        for i in range(1, 5):
            image_created = os.path.exists(blender_output_image_path)
            if image_created:
                break
            else:
                print(f"Image not created at {blender_output_image_path}, waiting 1 second and trying again...")
                time.sleep(1)

        if not image_created:
            print(f"Image not created at {blender_output_image_path}")
            return
    else:
        result = subprocess.run([blender_path, "-b", blend_file_path, "-o", f"""//{image_folder_name}/{blend_file_path.stem}""", "-F", "PNG", "-s", str(frame_count_info["start"]), "-e", str(frame_count_info["end"]), "-a"], shell=True)
        print(f"Blender render command result return code: {str(result.returncode)}")
        images_folder = os.path.join(blend_file_folder, image_folder_name)

        first_blender_output_image_path = os.path.join(blend_file_folder, image_folder_name, f'{blend_file_path.stem}{frame_count_info["start"]:04d}.png')
        last_blender_output_image_path = os.path.join(blend_file_folder, image_folder_name, f'{blend_file_path.stem}{frame_count_info["end"]:04d}.png')
        first_image_created = False
        last_image_created = False
        for i in range(1, 5):
            first_image_created = os.path.exists(first_blender_output_image_path)
            last_image_created = os.path.exists(last_blender_output_image_path)
            if first_image_created and last_image_created:
                break
            else:
                print(f"Images not created at {first_blender_output_image_path} or {last_blender_output_image_path}, waiting 1 second and trying again...")
                time.sleep(1)

        if not first_image_created or not last_image_created:
            print(f"Images not created at {first_blender_output_image_path} or {last_blender_output_image_path}")
            return

    path_parts = blend_file_path.parts
    source_folder_index = path_parts.index("source")
    mod_folder = path_parts[source_folder_index - 1]
    after_source_path = Path(*path_parts[source_folder_index + 1:])

    output_lua_info_path = os.path.join(blend_file_folder, f"{blend_file_path.stem}.lua")
    if combine_images or single_frame:
        mod_usable_output_image_path = ("__" + mod_folder + "__\\" + str(after_source_path)).replace("\\", "/").replace(".blend", ".png")
        output_image_path = os.path.join(blend_file_folder, f"{blend_file_path.stem}.png")
        (atlas_image_count, lines_per_file, line_length, atlas_width, atlas_height, tile_width, tile_height) = create_texture_atlas(images_folder, output_image_path)
        create_lua_sprite_sheet_info_file(mod_usable_output_image_path, output_lua_info_path, atlas_image_count, lines_per_file, line_length, atlas_width, atlas_height, tile_width, tile_height)
    else:
        (output_image_paths, image_sizes) = create_image_files(images_folder, blend_file_folder, blend_file_path.stem)
        mod_usable_output_image_paths = [("__" + mod_folder + "__\\" + str(after_source_path.parent) + "\\" + Path(path).name).replace("\\", "/") for path in output_image_paths]
        create_lua_images_info_file(mod_usable_output_image_paths, image_sizes, output_lua_info_path)
    shutil.rmtree(images_folder)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        prog="Sprite Atlas Creator",
        description="Takes in a folder and combines all png's in that folder into a single texture sheet"
    )
    parser.add_argument("blend_file_path", help="The *.blend file path for these textures")
    parser.add_argument("--combine", action="store_true", help="Combine all images into a single texture atlas")
    args = parser.parse_args()

    absolute_blend_file_path = Path(os.path.join(os.getcwd(), Path(args.blend_file_path)))
    main(absolute_blend_file_path, args.combine)