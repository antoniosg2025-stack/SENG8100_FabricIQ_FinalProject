# FabricIQ – SENG8100 Final Project (Portfolio 3)

**Use case:** A fabric inspector can select a registered roll, upload a fabric image and receive a clear image-quality validation result.

## Repository structure
| File / folder | Purpose | Owner |
|---|---|---|
| `FabricIQ_Prototype.ipynb` | Main deliverable: runs the use case top to bottom (Restart and Run All) | Team (integration: Antonio) |
| `rolls.py` | Roll registration and selection (local CSV) | John |
| `image_validation.py` | Image decoding, minimum dimensions, pass/fail message | Preethi |
| `app.py` | Optional Streamlit screen for the demo | Jasper |
| `data/` | `dataset.csv` used by the notebook | Team |
| `samples/` | Sample fabric images and test cases | Asangika |
| `requirements.txt` | Python packages | Antonio |

## How to run
1. `python -m venv .venv`
2. Activate it (Windows: `.venv\Scripts\activate`)
3. `pip install -r requirements.txt`
4. Open `FabricIQ_Prototype.ipynb` and click **Restart and Run All**

## Data source
To be completed by the team: where `data/dataset.csv` and the images in `samples/` come from (link, or "created by the team").
