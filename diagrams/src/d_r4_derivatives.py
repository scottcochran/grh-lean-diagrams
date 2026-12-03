"""R4 — `New/Derivatives`, file by file: the 23 files of the folder, each a card, laid out from their own import
lines, with the files outside the folder that they import.

The folder is one of the eight of the argument. Its title, its sections and every count in the subtitle are read
from `GUIDE.md` and the import lines when the poster is built (topic.folder_poster); this module records the two
lists the build compares with the files."""
import topic

ID, SLUG = "R4", "derivatives"
FOLDER = "New/Derivatives"

# The `import` lines between the drawn files, (imported, importer). The build fails if the files have others.
EXPECTED = [
    ("New/Derivatives/Divisibility/Count", "New/Derivatives/Vacuum/Divisibility"),
    ("New/Derivatives/Divisibility/NormalForm", "New/Derivatives/FormalGroup/ThetaProducts"),
    ("New/Derivatives/Divisibility/NullFrames", "New/Derivatives/Divisibility/Count"),
    ("New/Derivatives/Field/ChosenPlaces", "New/Derivatives/Vacuum/ShortVectors"),
    ("New/Derivatives/Field/PrimeDecomposition", "New/Derivatives/Field/WeilData"),
    ("New/Derivatives/Field/WeilData", "New/Derivatives/Vacuum/TightFrames"),
    ("New/Derivatives/FormalGroup/Exponent", "New/Derivatives/FormalGroup/ThetaProducts"),
    ("New/Derivatives/FormalGroup/FrobeniusCongruence", "New/Derivatives/FormalGroup/Exponent"),
    ("New/Derivatives/FormalGroup/Resolution", "New/Derivatives/FormalGroup/ThetaProducts"),
    ("New/Derivatives/FormalGroup/Resolution", "New/Derivatives/Vacuum/JetIntegrality"),
    ("New/Derivatives/FormalGroup/Resolution", "New/Derivatives/Vacuum/Scale"),
    ("New/Derivatives/FormalGroup/ThetaProducts", "New/Derivatives/Divisibility/Count"),
    ("New/Derivatives/FormalGroup/ThetaProducts", "New/Derivatives/Sharpness/NearPairs"),
    ("New/Derivatives/FormalGroup/ThetaProducts", "New/Derivatives/Sharpness/OneCurve"),
    ("New/Derivatives/Sharpness/Cases", "New/Derivatives/Sharpness/BoundAttained"),
    ("New/Derivatives/Sharpness/Couplings", "New/Derivatives/Sharpness/Cases"),
    ("New/Derivatives/Sharpness/LeastValuation", "New/Derivatives/Sharpness/Couplings"),
    ("New/Derivatives/Sharpness/NearPairs", "New/Derivatives/Sharpness/Cases"),
    ("New/Derivatives/Sharpness/OneCurve", "New/Derivatives/Sharpness/LeastValuation"),
    ("New/Derivatives/Vacuum/IntegralVacuum", "New/Derivatives/Vacuum/JetIntegrality"),
    ("New/Derivatives/Vacuum/IntegralVacuum", "New/Derivatives/Vacuum/Scale"),
    ("New/Derivatives/Vacuum/JetIntegrality", "New/Derivatives/Vacuum/StandardDataProducts"),
    ("New/Derivatives/Vacuum/Scale", "New/Derivatives/Sharpness/Cases"),
    ("New/Derivatives/Vacuum/Scale", "New/Derivatives/Vacuum/Divisibility"),
    ("New/Derivatives/Vacuum/ShortVectors", "New/Derivatives/Vacuum/StandardDataProducts"),
    ("New/Derivatives/Vacuum/StandardDataProducts", "New/Derivatives/Vacuum/Divisibility"),
    ("New/Derivatives/Vacuum/TightFrames", "New/Derivatives/FormalGroup/ThetaProducts"),
    ("New/Derivatives/Vacuum/TightFrames", "New/Derivatives/Vacuum/IntegralVacuum"),
]
# The files outside the folder that the drawn files import. The build fails if they import others.
OUTSIDE = [
    "Lib/Adelic/AutomorphicForms/PAdicGauge", "Lib/CM/ChowlaSelberg", "Lib/CM/FiniteLattices",
    "Lib/CM/FormalGroup/FormalParameter", "Lib/CM/Integrality/LogTheta",
    "Lib/ClassField/Global/CMSplittingCharacters", "Lib/ClassField/HeckeCharacter/AlgebraicValues",
    "Lib/ClassField/Places/ValuationSubrings", "Lib/Cohomology/Etale/Basic", "Lib/General/Algebra/SeriesBounds",
    "Lib/General/Algebra/SeriesCongruences", "Lib/General/NumberTheory/PadicLimitsValuation",
    "Lib/Shimura/Uniformisation/HolomorphicFamilies", "Lib/Weil/Construction/CanonicalTheta",
    "Lib/Weil/Construction/FourierInversion", "Lib/Weil/Construction/ThetaJets",
    "New/Reduction/Data/FieldsAndPlaces", "New/Reduction/Data/Magnitudes",
    "New/UpperBound/Seesaw/AdmissibleCombinations", "New/UpperBound/Size/ShortColumns",
]


def build():
    return topic.folder_poster(ID, FOLDER, EXPECTED, OUTSIDE)
