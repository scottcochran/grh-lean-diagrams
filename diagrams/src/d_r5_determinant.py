"""R5 — `New/Determinant`, file by file: the 33 files of the folder, each a card, laid out from their own import
lines, with the files outside the folder that they import.

The folder is one of the eight of the argument. Its title, its sections and every count in the subtitle are read
from `GUIDE.md` and the import lines when the poster is built (topic.folder_poster); this module records the two
lists the build compares with the files."""
import topic

ID, SLUG = "R5", "determinant"
FOLDER = "New/Determinant"

# The `import` lines between the drawn files, (imported, importer). The build fails if the files have others.
EXPECTED = [
    ("New/Determinant/AuxiliaryForms/DeepLevelPoincarePeriod", "New/Determinant/AuxiliaryForms/DeepLevelVanishing"),
    ("New/Determinant/AuxiliaryForms/DeepLevelVanishing", "New/Determinant/AuxiliaryForms/FirstPath"),
    ("New/Determinant/AuxiliaryForms/DiagonalTurns", "New/Determinant/AuxiliaryForms/SpanningForms"),
    ("New/Determinant/AuxiliaryForms/FirstPath", "New/Determinant/AuxiliaryForms/SpanningForms"),
    ("New/Determinant/AuxiliaryForms/GridFirstColumns", "New/Determinant/AuxiliaryForms/FirstPath"),
    ("New/Determinant/AuxiliaryForms/GridFirstColumns", "New/Determinant/AuxiliaryForms/LastPath"),
    ("New/Determinant/AuxiliaryForms/GridPaths", "New/Determinant/AuxiliaryForms/PathData"),
    ("New/Determinant/AuxiliaryForms/GridPaths", "New/Determinant/Chain/Moduli"),
    ("New/Determinant/AuxiliaryForms/LastPath", "New/Determinant/AuxiliaryForms/SpanningForms"),
    ("New/Determinant/AuxiliaryForms/PathData", "New/Determinant/AuxiliaryForms/DeepLevelVanishing"),
    ("New/Determinant/AuxiliaryForms/PathData", "New/Determinant/AuxiliaryForms/GridFirstColumns"),
    ("New/Determinant/AuxiliaryForms/PathData", "New/Determinant/AuxiliaryForms/Turns"),
    ("New/Determinant/AuxiliaryForms/PathData", "New/Determinant/Chain/TriangleLifts"),
    ("New/Determinant/AuxiliaryForms/RegularParameters", "New/Determinant/AuxiliaryForms/LastPath"),
    ("New/Determinant/AuxiliaryForms/SpanningForms", "New/Determinant/Twist/LongForms"),
    ("New/Determinant/AuxiliaryForms/Turns", "New/Determinant/AuxiliaryForms/DiagonalTurns"),
    ("New/Determinant/Chain/ChainNorms", "New/Determinant/AuxiliaryForms/FirstPath"),
    ("New/Determinant/Chain/ChainNorms", "New/Determinant/Chain/NormOfChain"),
    ("New/Determinant/Chain/Moduli", "New/Determinant/AuxiliaryForms/GridFirstColumns"),
    ("New/Determinant/Chain/Moduli", "New/Determinant/AuxiliaryForms/Turns"),
    ("New/Determinant/Chain/Moduli", "New/Determinant/Chain/ChainNorms"),
    ("New/Determinant/Chain/SquareLaw", "New/Determinant/AuxiliaryForms/PathData"),
    ("New/Determinant/Chain/SquareLaw", "New/Determinant/Exchange/OneSquare"),
    ("New/Determinant/Chain/TriangleLifts", "New/Determinant/Chain/ChainNorms"),
    ("New/Determinant/Chain/TriangleNorms", "New/Determinant/Chain/ChainNorms"),
    ("New/Determinant/Exchange/ConeImage", "New/Determinant/Exchange/VanishingDescends"),
    ("New/Determinant/Exchange/EquivariantDifference", "New/Determinant/Exchange/LargeTriple"),
    ("New/Determinant/Exchange/LargeTriple", "New/Determinant/Exchange/RealVectors"),
    ("New/Determinant/Exchange/LargeTriple", "New/Determinant/Exchange/RemovingPlanes"),
    ("New/Determinant/Exchange/MatchingPartners", "New/Determinant/Chain/SquareLaw"),
    ("New/Determinant/Exchange/MatchingPartners", "New/Determinant/Exchange/EquivariantDifference"),
    ("New/Determinant/Exchange/MatchingPartners", "New/Determinant/Exchange/StableSpacesStandardData"),
    ("New/Determinant/Exchange/NegativeIndices", "New/Determinant/Exchange/LargeTriple"),
    ("New/Determinant/Exchange/OneSquare", "New/Determinant/AuxiliaryForms/Turns"),
    ("New/Determinant/Exchange/OneSquare", "New/Determinant/Chain/ChainNorms"),
    ("New/Determinant/Exchange/RealVectors", "New/Determinant/Exchange/TheoremForPartners"),
    ("New/Determinant/Exchange/RemovingPlanes", "New/Determinant/Chain/TriangleLifts"),
    ("New/Determinant/Exchange/RemovingPlanes", "New/Determinant/Exchange/VanishingDescends"),
    ("New/Determinant/Exchange/StableSpacesStandardData", "New/Determinant/Exchange/LargeTriple"),
    ("New/Determinant/Exchange/TheoremForPartners", "New/Determinant/Exchange/ExplicitMatching"),
    ("New/Determinant/Exchange/TheoremForPartners", "New/Determinant/Exchange/OneSquare"),
    ("New/Determinant/Exchange/VanishingDescends", "New/Determinant/Exchange/TheoremForPartners"),
    ("New/Determinant/Twist/FitTwists", "New/Determinant/AuxiliaryForms/PathData"),
]
# The files outside the folder that the drawn files import. The build fails if they import others.
OUTSIDE = [
    "Lib/Adelic/TraceFormula/OrbitalUnfolding", "Lib/Adelic/Witt/SmoothWitt", "Lib/Base",
    "Lib/GLn/SchurModule/Polarisation", "Lib/General/Groups/IndexOfProduct",
    "Lib/SiegelWeil/Formula/StrongApproximation", "Lib/SiegelWeil/RallisInner/SharpData",
    "Lib/SiegelWeil/Tower/FunctionalEquation", "Lib/SiegelWeil/Tower/LargeSideConstantTerm",
    "Lib/SiegelWeil/Tower/LineGaussSums", "Lib/Weil/DualPair/Flip", "Lib/Weil/MixedModel/TargetZeroTerm",
    "Lib/Weil/Periods/DescentVanishing", "Lib/Weil/Seesaw", "New/Appendix/DiscreteSeries/PositionGroup",
    "New/Appendix/DiscreteSeries/SteepParameters", "New/Congruences/FitTwistsExist",
    "New/OneLift/ComparisonOperator/DeterminantProducts", "New/OneLift/ComparisonOperator/ExchangeData",
    "New/OneLift/ComparisonOperator/FirstFactors", "New/OneLift/ComparisonOperator/GluedLattices",
    "New/OneLift/ComparisonOperator/OneExchange", "New/OneLift/HeckeValues/CharacterLift",
    "New/OneLift/HeckeValues/CharacterLiftNorm", "New/OneLift/HeckeValues/TwistedRatio",
    "New/OneLift/LiftVolumeHeight", "New/OneLift/TestedForms", "New/Reduction/IntegralTargetForms",
    "New/Reduction/Lattices/Heights", "New/Spanning/Multiplicities/EqualMultiplicities",
    "New/Spanning/Multiplicities/HeckeEigensystems", "New/UpperBound/Kernels/JetConjugatesAndBounds",
    "New/UpperBound/Objects/AuxiliaryPair", "New/UpperBound/Objects/Columns", "New/UpperBound/Objects/Parameters",
    "New/UpperBound/Objects/RowChain", "New/UpperBound/Seesaw/LevelIdeles", "New/UpperBound/Size/ArchimedeanSize",
]


def build():
    return topic.folder_poster(ID, FOLDER, EXPECTED, OUTSIDE)
