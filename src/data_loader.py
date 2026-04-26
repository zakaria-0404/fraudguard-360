"""
Module de chargement des données IEEE-CIS Fraud Detection.

Ce module fournit des fonctions réutilisables pour charger le dataset
de manière cohérente à travers tous les notebooks et scripts du projet.

Usage:
    from src.data_loader import load_raw_data, load_processed_data

    train_tx, train_id, test_tx, test_id = load_raw_data()
    df = load_processed_data('train')
"""

import os
from pathlib import Path
from typing import Tuple, Optional
import pandas as pd


# Chemins par défaut (adaptés Colab + local)
DEFAULT_DATA_DIR = os.environ.get(
    'FRAUDGUARD_DATA_DIR',
    '/content/drive/MyDrive/fraudguard-360/data'
)


def load_raw_data(
    data_dir: Optional[str] = None
) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Charge les 4 fichiers CSV bruts du dataset IEEE-CIS.

    Args:
        data_dir: Chemin vers le dossier contenant les CSV.
                  Par défaut utilise FRAUDGUARD_DATA_DIR.

    Returns:
        Tuple (train_transaction, train_identity, test_transaction, test_identity)

    Raises:
        FileNotFoundError: Si un des fichiers est absent.
    """
    data_dir = Path(data_dir or DEFAULT_DATA_DIR) / 'raw'

    if not data_dir.exists():
        raise FileNotFoundError(
            f"Dossier de données introuvable : {data_dir}\n"
            "→ Exécute d'abord notebooks/01_setup.ipynb pour télécharger le dataset."
        )

    required = ['train_transaction.csv', 'train_identity.csv',
                'test_transaction.csv', 'test_identity.csv']
    missing = [f for f in required if not (data_dir / f).exists()]
    if missing:
        raise FileNotFoundError(f"Fichiers manquants : {missing}")

    print(f"Chargement depuis {data_dir} ...")
    train_tx = pd.read_csv(data_dir / 'train_transaction.csv')
    train_id = pd.read_csv(data_dir / 'train_identity.csv')
    test_tx = pd.read_csv(data_dir / 'test_transaction.csv')
    test_id = pd.read_csv(data_dir / 'test_identity.csv')

    print(f"  train_transaction : {train_tx.shape}")
    print(f"  train_identity    : {train_id.shape}")
    print(f"  test_transaction  : {test_tx.shape}")
    print(f"  test_identity     : {test_id.shape}")

    return train_tx, train_id, test_tx, test_id


def load_processed_data(
    split: str = 'train',
    data_dir: Optional[str] = None
) -> pd.DataFrame:
    """
    Charge les données au format Parquet (10× plus rapide que CSV).

    Args:
        split: 'train' ou 'test'
        data_dir: Chemin vers le dossier racine data/

    Returns:
        DataFrame avec transaction + identity joints sur TransactionID.
    """
    if split not in ('train', 'test'):
        raise ValueError(f"split doit être 'train' ou 'test', reçu: {split}")

    data_dir = Path(data_dir or DEFAULT_DATA_DIR) / 'processed'

    tx = pd.read_parquet(data_dir / f'{split}_transaction.parquet')
    id_df = pd.read_parquet(data_dir / f'{split}_identity.parquet')

    # Jointure sur TransactionID
    df = tx.merge(id_df, on='TransactionID', how='left')

    print(f"Chargé {split} : {df.shape}")
    return df


def get_feature_groups(df: pd.DataFrame) -> dict:
    """
    Regroupe les features par type pour faciliter l'exploration.

    Le dataset IEEE-CIS a une structure particulière avec des groupes
    de colonnes : C1-C14 (counts), D1-D15 (delta time), V1-V339 (Vesta
    engineered features), M1-M9 (match), etc.

    Returns:
        Dict {nom_groupe: [colonnes]}
    """
    groups = {
        'target': ['isFraud'],
        'time': ['TransactionDT'],
        'amount': ['TransactionAmt'],
        'product': ['ProductCD'],
        'card': [c for c in df.columns if c.startswith('card')],
        'addr': [c for c in df.columns if c.startswith('addr')],
        'email': [c for c in df.columns if 'emaildomain' in c],
        'counts_C': [c for c in df.columns if c.startswith('C') and c[1:].isdigit()],
        'delta_D': [c for c in df.columns if c.startswith('D') and c[1:].isdigit()],
        'match_M': [c for c in df.columns if c.startswith('M') and c[1:].isdigit()],
        'vesta_V': [c for c in df.columns if c.startswith('V') and c[1:].isdigit()],
        'identity': [c for c in df.columns if c.startswith('id_')],
        'device': [c for c in df.columns if 'Device' in c or 'Browser' in c],
    }
    # Ne garder que les groupes non vides
    return {k: v for k, v in groups.items() if v}


if __name__ == '__main__':
    # Test rapide
    train_tx, train_id, test_tx, test_id = load_raw_data()
    groups = get_feature_groups(train_tx)
    print("\nGroupes de features détectés :")
    for name, cols in groups.items():
        print(f"  {name:15s} : {len(cols)} colonnes")
