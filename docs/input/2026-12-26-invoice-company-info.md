# Coordonnées entreprise sur les factures (staff + option)

## Status
ready-for-github

## Change type
feature

## Summary

Permettre au staff d’**ajouter / contrôler les informations de compagnie** affichées sur une facture (aperçu CRM et lien public client), au lieu de dépendre uniquement des variables `COMPANY_*` ou d’un nom codé en dur dans l’UI staff.

## Motivation

- Aujourd’hui le **lien public** injecte nom, courriel, adresse et téléphone depuis `COMPANY_*` (`backend/app/core/config.py`).
- L’**aperçu staff** (`InvoiceDetailPage`) n’affiche que le nom codé en dur « M2 Solution », sans adresse ni courriel.
- Le formulaire **nouvelle / édition facture** ne propose aucun champ ni option pour les coordonnées émetteur.

## Detailed intent

**Choix utilisateur (2026-12-26) : hybride** — défauts globaux + override possible sur chaque facture (brouillon).

### Réglages globaux (CRM)

- UI **Paramètres entreprise** : nom, adresse (multiligne), téléphone, courriel, **site web** (ordre d’affichage sur la facture).
- Persistance en base (singleton ou table `company_settings`) ; **seed initial** depuis `COMPANY_*` au déploiement / première migration si pratique.
- API staff : `GET` / `PATCH` (auth JWT) pour lire et mettre à jour les défauts.

### Par facture (brouillon)

- Formulaire nouvelle / édition :
  - Case **« Afficher les coordonnées de l’entreprise sur cette facture »** (défaut : cochée).
  - Champs émetteur préremplis depuis les réglages globaux ; modifiables par facture tant que `draft`.
- À l’**envoi** (`POST …/send`) : **snapshot** des quatre champs + flag sur la ligne `invoices` pour le lien public et l’aperçu staff (indépendant des futurs changements globaux).
- Colonnes proposées : `show_company_on_invoice` (bool), `company_name`, `company_address`, `company_phone`, `company_email`, `company_website` (nullable si masqué).

### Affichage document

- `InvoiceDocument` : si flag actif, bloc en-tête comme aujourd’hui sur le public ; sinon masquer coordonnées (ou nom seul — à confirmer avec maquette photo utilisateur).
- Staff `GET /api/invoices/{id}` : renvoie les champs snapshot (brouillon : valeurs courantes du formulaire / défauts).

### Maquette (photo utilisateur)

Bloc émetteur **en haut à gauche** du document, empilé verticalement, texte sombre sur fond clair :

1. **Nom** — gras / plus grand (ex. *ExpressFix Mobile*)
2. **Adresse** — une ligne ou multiligne (ex. *159 Rue du Chèvrefeuille, Granby QC J2H 3A3*)
3. **Téléphone** (ex. *4508300990*)
4. **Courriel** (ex. *contact@expressfixmobile.ca*)
5. **Site web** (ex. *www.expressfixmobile.ca*) — **nouveau champ** vs `COMPANY_*` actuels

Pas de logo sur la maquette. Aligner `InvoiceDocument` sur cet ordre et ce style (déjà proche du header actuel ; ajouter `companyWebsite` et le rendre optionnel si vide).

## Constraints

- Pipeline : issue GitHub + PR avant merge (`code-change-pipeline`).
- Documenter dans `docs/features/invoices.md` (et `architecture.md` si persistance / env change).
- v1 invoices : pas d’édition après `sent` — toute donnée par facture doit être fixée au brouillon ou à l’envoi.
- Pas de multi-tenant dans ce repo.

## Open questions

1. ~~Hybride~~ — confirmé.
2. ~~Champs~~ — nom, adresse, téléphone, courriel, **site web** (pas de taxes pour l’instant).
3. ~~Layout~~ — photo reçue (bloc gauche, 5 lignes ci-dessus).
4. Si case décochée : masquer **tout** le bloc émetteur (défaut proposé) — à confirmer si tu veux garder le nom seul.

## Risks and criticism

- Dupliquer `COMPANY_*` en base sans stratégie de migration crée deux sources de vérité.
- Snapshot à l’envoi augmente le schéma et les tests; nécessaire si overrides par facture.
- Édition globale en UI sans auth roles : seul staff JWT aujourd’hui — acceptable pour instance mono-entreprise.

## Acceptance criteria (draft)

- Given staff connecté, When je crée ou édite un brouillon de facture, Then je peux configurer l’affichage des coordonnées entreprise selon l’option retenue.
- Given facture envoyée avec coordonnées configurées, When le client ouvre le lien public, Then le document affiche les mêmes coordonnées que l’aperçu staff.
- Given case « masquer coordonnées » (si applicable), When j’affiche la facture, Then le bloc émetteur respecte ce choix.