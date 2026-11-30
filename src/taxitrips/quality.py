import pandas as pd


def check_missing_values(df: pd.DataFrame) -> pd.Series:
    """Affiche le pourcentage de valeurs manquantes par colonne.

    Args:
        df: DataFrame des trajets.

    Returns:
        Pourcentage de valeurs nulles par colonne (Series indexee par colonne).

    Raises:
        ValueError: si le DataFrame est vide.
    """
    if df.empty:
        raise ValueError("Le DataFrame est vide : calcul impossible.")

    missing_pct = (df.isna().mean() * 100).round(2)
    print("Pourcentage de valeurs manquantes par colonne :")
    print(missing_pct.to_string())
    return missing_pct
