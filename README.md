# FabricIQ – SENG8100 Final Project (Portfolio 3)

**Use case:** A fabric inspector can register or select a fabric roll, upload and preview a photograph, and receive a clear image-quality acceptance or rejection result before future defect analysis.

## How it works
1. **Register or select a roll** – enter Roll ID, fabric type and colour. Rolls are saved in `data/fabric_rolls.csv`; duplicate IDs and empty fields are rejected.
2. **Upload an image** – JPG, JPEG or PNG, linked to the selected Roll ID, with a preview.
3. **Validate** – the image must decode as a real JPEG or PNG, be at least 224 × 224 pixels, and pass a sharpness check (variance of the Laplacian).
4. **Result** – *Accepted: ready for future inspection*, or *Rejected* with the reasons, so the inspector can upload another image.

## Repository structure
| File / folder | Purpose | Owner |
|---|---|---|
| `FabricIQ_Prototype.ipynb` | Notebook that runs the use case from input to result | Antonio Sainz |
| `app.py` | Main Streamlit app; connects the modules | Antonio Sainz |
| `roll_registration.py` | Roll registration and selection (CSV) | John Buni |
| `data/fabric_rolls.csv` | Saved rolls (`roll_id,fabric_type,color`) | John Buni |
| `sample_images/` | Sample fabric images and their notes | John Buni |
| `image_validation.py` | Image quality checks (format, size, sharpness) | Preethi Vasudevan Nair |
| `image_upload.py` | Upload, preview and result screen | Jasper Lim |
| `tests/` | Automated tests (one file per member, plus end-to-end tests) | All |
| `requirements.txt`, `README.md`, `.gitignore` | Setup and documentation | Antonio Sainz |

## Prerequisites
- Python 3.12
- Git

## Installation (Windows PowerShell)
```
git clone https://github.com/antoniosg2025-stack/SENG8100_FabricIQ_FinalProject.git
cd SENG8100_FabricIQ_FinalProject
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Run the notebook
```
.venv\Scripts\python.exe -m notebook FabricIQ_Prototype.ipynb
```
Then choose **Kernel > Restart Kernel and Run All Cells**. Change `ROLL_ID`, `FABRIC_TYPE`, `COLOR` or `IMAGE_FILE` in the *Input* cell to try another roll or image.

## Run the app
```
.venv\Scripts\python.exe -m streamlit run app.py
```

## Run the tests
```
.venv\Scripts\python.exe -m pytest
```
`tests/test_end_to_end.py` runs the full app with the sample images and covers: missing roll, valid roll, valid image, invalid image (blurred and too small) and replacing an image.

## Data sources
- `data/fabric_rolls.csv` is created by the team. It holds one example roll (`ROLL-001`, Denim, Blue) registered by the notebook, and grows as more rolls are registered.
- The images in `sample_images/` are synthetic test images generated with AI by the team (no external photographs were used). Details, sizes and expected results are in `sample_images/JOHN_SAMPLES.md`.

## Limitations
- This sprint checks image quality only; it does **not** detect fabric defects. An accepted image only means it is ready for later inspection.
- A clear photo of any fabric can pass, even if it shows a defect.
- The sharpness threshold is a simple rule, not a trained AI model.
- Rolls are stored in a local CSV file; there is no database, login or online hosting.

## Team
| Member | Contribution |
|---|---|
| John Buni | Roll registration and selection, sample images, roll tests |
| Preethi Vasudevan Nair | Image quality validation and its tests; Scrum Master and sprint board |
| Jasper Lim | Upload, preview and result screen |
| Antonio Sainz | Repository, environment, integration (`app.py`), end-to-end tests and README |
