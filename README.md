# FabricIQ – SENG8100 Final Project (Portfolio 3)

**Use case:** A fabric inspector can register or select a fabric roll, upload and preview a photograph, and receive a clear image-quality acceptance or rejection result before future defect analysis.

## Repository structure
| File / folder | Purpose | Owner |
|---|---|---|
| `app.py` | Main Streamlit app; connects the modules | Antonio |
| `roll_registration.py` | Roll registration and selection (CSV) | John |
| `data/fabric_rolls.csv` | Saved rolls (`roll_id,fabric_type,color`) | John |
| `sample_images/` | Sample fabric images with source notes | John |
| `image_validation.py` | Image quality checks (format, size, sharpness) | Preethi |
| `image_upload.py` | Upload, preview and result screen | Jasper |
| `tests/` | Tests (one file per member) | All |
| `requirements.txt`, `README.md`, `.gitignore` | Setup and documentation | Antonio |

## How to run (Python 3.12)
1. `python -m venv .venv`
2. Windows PowerShell: `.venv\Scripts\Activate.ps1`
3. `python -m pip install -r requirements.txt`
4. `python -m streamlit run app.py`
5. Tests: `python -m pytest`

## Team workflow
Each member: clone, create a branch (`git switch -c feature/<your-part>`), commit, push and open a pull request. Pull the latest `main` before integration. Never commit credentials.

## Data sources
To be completed: source and permission of each image in `sample_images/`.

## Limitations
This sprint checks image quality only. It does not detect fabric defects.
