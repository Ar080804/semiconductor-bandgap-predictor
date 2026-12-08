# Semiconductor Band Gap Predictor

A Streamlit demo for exploring how formation energy and exfoliation energy affect a predicted band gap. Move the two sliders and select **Predict Band Gap** to display the model output in electron volts.

## Run locally

From the repository root, use a Python environment with the following dependencies. Training locally creates the model used by the app.

```sh
python -m pip install numpy pandas scikit-learn streamlit
python main.py
python -m streamlit run app.py
```

## How the demo works

| Stage | File | Details |
|---|---|---|
| Generate data | [generate_data.py](generate_data.py) | Generates 500 synthetic records with a fixed seed. The target combines the two energy features with noise. |
| Train and evaluate | [main.py](main.py) | Fits a 100-tree random forest on an 80/20 split and prints held-out R² and mean squared error. |
| Predict | [app.py](app.py) | Reads the trained model, accepts the energy inputs and displays the predicted band gap. |

The held-out metrics measure how well the model recovers the synthetic relationship. Experimental validation would require independently measured band gaps.

[Back to the project portfolio](https://github.com/Ar080804/my-projects)
