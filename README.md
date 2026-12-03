# The Python Code Base

![Python](https://img.shields.io/badge/python-3.x-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-computer%20vision-5C3EE8)

A personal collection of **70 self-contained Python files** — practice exercises and small computer-vision projects written while learning the language and OpenCV.

## Layout

| Folder | Count | What's inside |
|---|---|---|
| `python_challenges/` | 40 | Beginner-to-advanced Python practice: syntax, data structures, algorithms, small programs |
| `opencv_projects/` | 30 | OpenCV projects from basics (load/convert/resize) up to edge/contour/face/motion detection and video capture |

## Running

Each file is standalone. Run any of them directly:

```bash
python3 python_challenges/<file>.py
```

The OpenCV projects need OpenCV installed:

```bash
pip install opencv-python
python3 opencv_projects/01_load_display_image.py
```

Some projects read from a webcam or an image file — check the top of each script for what it expects.
