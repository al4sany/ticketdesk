#!/usr/bin/env bash
# rapport.sh -- résume un dossier du dépôt (version corrigée et testée).
# Usage : ./scripts/rapport.sh <dossier>
# Codes de sortie : 0 succès, 1 dossier introuvable, 2 mauvais usage.
set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "Usage : $0 <dossier>" >&2
  exit 2
fi
dossier="$1"
if [[ ! -d "$dossier" ]]; then
  echo "Erreur : dossier introuvable : $dossier" >&2
  exit 1
fi

sortie="rapport-$(date +%F).txt"
cd -- "$dossier"
{
  echo "Rapport du dossier $dossier"
  for f in *.py; do
    [[ -e "$f" ]] || continue
    echo "$f : $(wc -l < "$f") lignes"
  done
  if ! git rev-parse --is-inside-work-tree > /dev/null 2>&1; then
    echo "Pas un dépôt Git"
  elif [[ -z "$(git status --porcelain)" ]]; then
    echo "Dépôt propre"
  else
    echo "Dépôt modifié"
  fi
} > "$sortie"
cat -- "$sortie"
