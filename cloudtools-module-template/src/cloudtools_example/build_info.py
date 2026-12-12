"""Stałe wydania modułu, wpisywane przez wspólny build (cloudtools-internal). W repozytorium puste.

RELEASE i CORE_KEY_FINGERPRINT trafiają do ModuleSpec: wydanie modułu odmówi działania z core z kodu źródłowego
(podmiana core nie wyłączy licencji). Format: jedna stała w linii.
"""

RELEASE = False
CORE_KEY_FINGERPRINT = ""
BUILD_DATE = ""
