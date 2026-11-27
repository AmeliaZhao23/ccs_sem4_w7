# AI Test Lab — Lesson 7

A 50-minute follow-up to Digit Detective. Same local model; a new rule for when our app should say **Not sure**. We are using a model, not training or improving its weights.

## Open the whole folder first

Extract the ZIP. Open **AI Test Lab** as a folder; do not open a Python file from inside the ZIP. Keep `shared/` next to the scripts/notebooks. This is a complete folder, so no copying from last week's folder is required.

## Windows and Mac

1. Open the extracted folder in VS Code.
2. Select the same working Python interpreter used last week.
3. Open `desktop_starter.py`. Use **Run Python File**.
4. The browser opens `http://127.0.0.1:7860` on this device.
5. After editing: save, stop the old server with Ctrl+C, run again, refresh, and click **Test**.

Dependencies are unchanged from last week. Only if preparing a new environment, use its Python interpreter to run `python -m pip install -r requirements-desktop.txt` (`python3` where that is the installed command). Install before class, with adult support if needed. Do not change an already working interpreter.

`desktop_solution.py` is the direct teacher completion of the same starter. Do not give it to students before they try the TODOs.

## iPad / Carnets

1. Fully download and extract the folder in Files before class.
2. In Carnets, open `ipad_starter.ipynb` inside this folder.
3. Run the function cell, then the interface cell. The picture is visible before Test.
4. After every edit, run both code cells again. Use the newly displayed controls.
5. Save the notebook. Test closing and reopening on the actual school iPad before class.

Carnets needs NumPy, Pillow and ipywidgets. No Gradio server is used on iPad. A real Jupyter-kernel test is not a physical Carnets test.

## Three student-written changes

1. `score_percent = confidence * 100`
2. `if score_percent < threshold:`
3. `decision = "Not sure. Ask a human."`

Keep the provided formatting, else branch, model loader, input checks, interface and button wiring. See the slides and teacher notes for exact replacement points.

## Core test lab

Use **Sample 01**, **Sample 07** and **Sample 12**. For each picture, test minimum scores **50** and **80**. Click Test after changing the image or minimum score. Record six runs in `TEST_LOG.csv`, on paper, or in the supplied test-log handout. Read the top model label from the score panel even when the message says Not sure.

Dataset labels: Sample 01 is 0, Sample 07 is 3, Sample 12 is 5. The model does not read these labels. Sample numbers are positions in the fixed sorted bundled sample list, identical on both interfaces.

## Limits

- The threshold changes the app's decision message, not the model's ten scores or weights.
- A score above the threshold can still be wrong. A correct top label can still be withheld.
- 80 is a starting choice, not a scientifically validated safe threshold.
- Our rule compares the full unrounded score; displayed percentages are rounded.
- One handwritten digit per picture. No words, multi-digit numbers or general-object recognition.
- Model prediction runs locally without a teacher server, API key or model download. First-time installation still requires internet.
- Gradio uses a local browser on Windows/Mac; Carnets uses local notebook widgets. They run the same core function.

## Teacher files

`TEACHER_NOTES.md` has timings, TODO answers, test results and recovery routes. `VERIFICATION.md` records actual tests and device limits. `shared/MODEL_CARD.md` and the inherited `teacher_tools/` record the existing model's provenance; no new model training is claimed for Lesson 7.
