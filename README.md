# 📸 Simple GIF Maker

Turn two photos into a fun animated GIF with this easy Python script!

## What does this do?

It takes two pictures you have (named `im1.jpg` and `im2.jpg`) and creates a looping GIF that switches between them. Perfect for making simple animations, before/after comparisons, or just fun image combinations.

## What you need first

- A computer with Python installed (any recent version works)
- Two JPEG images ready (rename them to `im1.jpg` and `im2.jpg`)

## Quick Setup

1. **Install one thing** (open your terminal/command prompt and type):
   ```bash
   pip install imageio
   ```

2. **Get the script ready**:
   - Copy the Python code into a file called `Gif.py`
   - Put your two images (`im1.jpg` and `im2.jpg`) in the same folder as the script

3. **One small edit** (optional):
   - If your images are in a different folder, change this line in the code:
   ```python
   script_dir = r'C:\Users\LENOVO\Desktop\python'  # ← Change this to your folder path
   ```

## How to use it

Just run the script! In your terminal:

```bash
python Gif.py
```

That's it! If everything works, you'll get a `team.gif` file in the same folder.

## What you'll see

If it works:
```
✓ Success! GIF created at: C:\Users\LENOVO\Desktop\python\team.gif
```

If there's a problem (like missing images):
```
ERROR: File not found: im1.jpg
Please make sure im1.jpg is in the same folder as this script
```

