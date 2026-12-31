# ITA0508 - Computer Vision Lab

This repository contains eight Python computer vision experiments using OpenCV and NumPy. Each experiment is stored in a separate `exp` folder and loads `input.jpg` from that folder where applicable.

## Experiments

| Experiment | Script | Description |
| --- | --- | --- |
| 1 | `exp1/p1.py` | Converts an image to grayscale and saves `gray.jpg`. |
| 2 | `exp2/p2.py` | Applies a 15 x 15 Gaussian blur and saves `blur.jpg`. |
| 3 | `exp3/p3.py` | Uses Gaussian blur and Canny edge detection to create `edges.jpg`. |
| 4 | `exp4/p4.py` | Applies histogram equalization to a grayscale image and saves `histogram_equalized.jpg`. |
| 5 | `exp5/p5.py` | Calculates and plots minimum, maximum, and mean intensity levels for the Blue, Green, and Red channels. Saves each histogram as a JPEG image. |
| 6 | `exp6/p6.py` | Applies morphological erosion with a 5 x 5 kernel and saves `eroded.jpg`. |
| 7 | `exp7/p7.py` | Captures and displays video from a camera or a provided video file, with keyboard controls for playback speed. |
| 8 | `exp8/p8.py` | Applies morphological dilation with a 5 x 5 kernel and saves `dilated.jpg`. |

## Requirements

- Python 3
- OpenCV
- NumPy

Install the required packages with:

```bash
python -m pip install opencv-python numpy
```

## Running the Experiments

Run an experiment from the repository root:

```bash
python exp1/p1.py
python exp2/p2.py
python exp3/p3.py
python exp4/p4.py
python exp5/p5.py
python exp6/p6.py
python exp8/p8.py
```

Each script opens an OpenCV window and saves its generated output inside the corresponding experiment directory. Press `q` or close the window to exit.

For the video experiment, use the default camera:

```bash
python exp7/p7.py
```

Or provide a video file path:

```bash
python exp7/p7.py /path/to/video.mp4
```

Video controls:

- `s` - slow motion
- `n` - normal speed
- `f` - fast motion
- `q` - quit

## Output Images

The repository includes generated outputs for experiments 1-6 and 8. Experiment 7 produces live video output and does not save an output file.
