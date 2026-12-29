# Architecture — NanoOrbit

Pipeline Big Data distribué conçu en binôme (avec Allan Miguel Domguia — EFREI M1 PEX) pour une constellation de **48 nanosatellites** (7 sources hétérogènes, **10,2 M de lignes** au palier P3).

## Vue d'ensemble (3 zones HDFS)
- **Raw** : ingestion immuable des sources brutes.
- **Curated** : normalisation, conversions (ex. K → °C), déduplication, mise en quarantaine tracée (**10 105 lignes**), compactage **Parquet** partitionné.
- **Analytics** : modèle en étoile (4 dimensions, 3 faits) prêt pour les indicateurs quotidiens.

## Décisions d'architecture (ADR courtes)
- **Parquet partitionné + compactage** : réduit l'overhead des petits fichiers JSON et accélère les lectures.
- **SCD Type 2 sur les missions** : conserve l'historique des affectations pour éviter les erreurs de jointure temporelle.
- **Écrasement dynamique (`partitionOverwriteMode=dynamic`)** : sécurise les rejeux ciblés sans écraser l'historique hors périmètre.

## Modèle en étoile & exécution
- **Dimensions (4)** : satellites (avec historique SCD Type 2 sur les missions), dates, zones/stations, types d'anomalies.
- **Faits (3)** : télémétrie, passages/contacts, anomalies/quarantaine.
- **Workflow** : exécuter `notebooks/BDF_Projet_E1.ipynb` à `E4.ipynb` dans l'ordre sur le cluster Spark 3.5 + HDFS, puis lancer `python -m unittest discover -s tests -v`.
