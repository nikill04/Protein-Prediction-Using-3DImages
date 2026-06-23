# run C:/Users/vasir/Downloads/2kx9/pymol4.py


import os
import time
from pymol import cmd


def generate_rotation_images():
    # ======== CONFIGURATION ========
    BASE_PATH = r"C:\Users\vasir\Downloads\2kx9"  
    RESOLUTION = 1600 # 1200(Default), 2048 => HD, 3840 => 4K, Ultra HD

    DEBUG_MODE = True


    # ======== INITIALIZATION ========
    if DEBUG_MODE:
        print("=== Starting script execution ===")
        print(f"Working directory: {os.getcwd()}")
        print(f"Output path: {BASE_PATH}")


    os.makedirs(BASE_PATH, exist_ok=True)


    try:
     
        pdb_files = sorted([f for f in os.listdir(BASE_PATH) if f.endswith(".pdb")])


        if DEBUG_MODE:
            print(f"\nFound {len(pdb_files)} PDB files in directory")

        cmd.set("ray_opaque_background", 0)
        cmd.set("antialias", 2)
        cmd.set("specular", 0)
        cmd.set("ray_shadows", 0)
        cmd.set("cartoon_fancy_helices", 1)
        cmd.bg_color("white")


        for pdb_file in pdb_files:
            try:
                obj_name = os.path.splitext(pdb_file)[0]
                full_path = os.path.join(BASE_PATH, pdb_file)


                if DEBUG_MODE:
                    print(f"\nProcessing file: {full_path}")


                cmd.fetch(obj_name, async_=0, type="pdb1")
                cmd.hide("everything", obj_name)
                cmd.show("cartoon", obj_name)
                cmd.color("cyan", obj_name)
                cmd.zoom(obj_name, buffer=20)
                cmd.center(obj_name)


                initial_view = cmd.get_view()

                angles = [0, 45, 90, 135, 180]
                for x_angle in angles:
                    for y_angle in angles:
                        for z_angle in angles:
                            if DEBUG_MODE:
                                print(f"Rotating {obj_name} X:{x_angle}°, Y:{y_angle}°, Z:{z_angle}°")


                            cmd.set_view(initial_view)
                            cmd.turn('x', x_angle)
                            cmd.turn('y', y_angle)
                            cmd.turn('z', z_angle)
                            cmd.refresh()
                            time.sleep(0.05)


                            img_name = f"{obj_name}_x{x_angle}_y{y_angle}_z{z_angle}.png"
                            img_path = os.path.join(BASE_PATH, img_name)


                            if DEBUG_MODE:
                                print(f"Saving: {img_path}")
                            cmd.png(img_path, width=RESOLUTION, height=RESOLUTION)
                            '''
                                cmd.png(img_path, width=RESOLUTION, height=RESOLUTION, ray=1)
                                -> ray=1 tells PyMOL to ray trace the image, improving lighting, edges, and shadows.
                                -> It will take longer, but looks much better — great for publication-quality images.
                                -> (Optional) Use ray=1 in cmd.png(...) for smoother rendering.
                            '''
                            time.sleep(0.1)


                cmd.delete(obj_name)


            except Exception as e:
                print(f"Error processing {pdb_file}: {str(e)}")


    except Exception as e:
        print(f"Critical error: {str(e)}")


    print("\nScript execution completed. Check output directory.")
    cmd.quit()

generate_rotation_images()
