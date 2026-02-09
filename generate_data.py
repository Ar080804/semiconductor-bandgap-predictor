import pandas as pd
import numpy as np

# Set random seed
np.random.seed(42)

# 1. Define dummy materials
n_samples = 500
base_formulas = ['MoS2', 'WS2', 'MoSe2', 'WSe2', 'Graphene', 'BN', 'InSe', 'GaS', 'GaSe']
formulas = np.random.choice(base_formulas, n_samples)

# 2. Generate Inputs
# Formation Energy (eV/atom)
formation_energy = np.random.normal(loc=-0.5, scale=0.3, size=n_samples)

# Exfoliation Energy (meV/atom)
exfoliation_energy = np.random.uniform(20, 150, n_samples)

# 3. Generate Target (Band Gap) WITH A LOGICAL PATTERN
# This is the "Secret Sauce": Band Gap depends on Formation and Exfoliation energy
noise = np.random.normal(0, 0.1, n_samples)

# Formula: The AI will try to "discover" this math equation
band_gaps = (1.5 - (0.8 * formation_energy) + (0.01 * exfoliation_energy) + noise)

# Keep realistic (0 to 4 eV)
band_gaps = np.clip(band_gaps, 0.0, 4.0)

symmetries = np.random.choice(['P63/mmc', 'R3m', 'P-6m2', 'Pm-3m'], n_samples)

# 4. Create DataFrame
df = pd.DataFrame({
    'Material': formulas,
    'Band Gap (eV)': band_gaps.round(3),
    'Formation Energy (eV)': formation_energy.round(3),
    'Exfoliation Energy (meV/atom)': exfoliation_energy.round(1),
    'Symmetry': symmetries
})

df.to_csv("materials_data.csv", index=False)
print("✅ Smart data created!")