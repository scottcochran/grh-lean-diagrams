"""R6 — `New/OneLift`, file by file: the 24 files of the folder, each a card, laid out from their own import
lines, with the files outside the folder that they import.

The folder is one of the eight of the argument. Its title, its sections and every count in the subtitle are read
from `GUIDE.md` and the import lines when the poster is built (topic.folder_poster); this module records the two
lists the build compares with the files."""
import topic

ID, SLUG = "R6", "one-lift"
FOLDER = "New/OneLift"

# The `import` lines between the drawn files, (imported, importer). The build fails if the files have others.
EXPECTED = [
    ("New/OneLift/ComparisonOperator/DeterminantProducts", "New/OneLift/ComparisonOperator/LineCoordinates"),
    ("New/OneLift/ComparisonOperator/ExchangeData", "New/OneLift/ComparisonOperator/DeterminantProducts"),
    ("New/OneLift/ComparisonOperator/ExchangeData", "New/OneLift/ComparisonOperator/ThetaKernelEstimates"),
    ("New/OneLift/ComparisonOperator/FirstFactors", "New/OneLift/ComparisonOperator/ThreeExchanges"),
    ("New/OneLift/ComparisonOperator/FirstFactors", "New/OneLift/HeckeValues/AlgebraicPartIntegrality"),
    ("New/OneLift/ComparisonOperator/GluedForms", "New/OneLift/ComparisonOperator/GluingMaps"),
    ("New/OneLift/ComparisonOperator/GluedLattices", "New/OneLift/ComparisonOperator/GluedForms"),
    ("New/OneLift/ComparisonOperator/GluedLattices", "New/OneLift/ComparisonOperator/LineCoordinates"),
    ("New/OneLift/ComparisonOperator/GluedLattices", "New/OneLift/FalseLifts/HyperbolicPlaneStep"),
    ("New/OneLift/ComparisonOperator/GluedLattices", "New/OneLift/HeckeValues/CentralAction"),
    ("New/OneLift/ComparisonOperator/GluingMaps", "New/OneLift/LiftVolumeHeight"),
    ("New/OneLift/ComparisonOperator/LineCoordinates", "New/OneLift/ComparisonOperator/FirstFactors"),
    ("New/OneLift/ComparisonOperator/OneExchange", "New/OneLift/ComparisonOperator/GluedLattices"),
    ("New/OneLift/ComparisonOperator/ProductsSpan", "New/OneLift/ComparisonOperator/GluingMaps"),
    ("New/OneLift/ComparisonOperator/ThetaKernelEstimates", "New/OneLift/ComparisonOperator/ProductsSpan"),
    ("New/OneLift/ComparisonOperator/ThreeExchanges", "New/OneLift/ComparisonOperator/ProductsSpan"),
    ("New/OneLift/ComparisonOperator/ThreeExchanges", "New/OneLift/HeckeValues/TwistedValueHeights"),
    ("New/OneLift/FalseLifts/BottomOfTower", "New/OneLift/FalseLifts/HyperbolicPlaneStep"),
    ("New/OneLift/FalseLifts/HyperbolicPlaneStep", "New/OneLift/FalseLifts/PeriodsOfFalseLifts"),
    ("New/OneLift/FalseLifts/PeriodsOfFalseLifts", "New/OneLift/ComparisonOperator/GluingMaps"),
    ("New/OneLift/FalseLifts/PeriodsOfFalseLifts", "New/OneLift/HeckeValues/TwistedValueHeights"),
    ("New/OneLift/HeckeValues/AlgebraicPartIntegrality", "New/OneLift/HeckeValues/AlgebraicPartSize"),
    ("New/OneLift/HeckeValues/AlgebraicPartSize", "New/OneLift/HeckeValues/TwistedValueHeights"),
    ("New/OneLift/HeckeValues/CentralAction", "New/OneLift/HeckeValues/TwistedValueHeights"),
    ("New/OneLift/HeckeValues/CharacterLift", "New/OneLift/ComparisonOperator/ExchangeData"),
    ("New/OneLift/HeckeValues/CharacterLiftNorm", "New/OneLift/HeckeValues/CentralAction"),
    ("New/OneLift/HeckeValues/TwistedRatio", "New/OneLift/HeckeValues/AlgebraicPartSize"),
    ("New/OneLift/HeckeValues/TwistedValueHeights", "New/OneLift/LiftVolumeHeight"),
    ("New/OneLift/TestedForms", "New/OneLift/ComparisonOperator/GluedLattices"),
]
# The files outside the folder that the drawn files import. The build fails if they import others.
OUTSIDE = [
    "Lib/Adelic/AutomorphicForms/PAdicGauge", "Lib/DiscreteSeries/Bruhat/ComplexPlace",
    "Lib/DiscreteSeries/Holomorphic/ModelFunction", "Lib/DiscreteSeries/Holomorphic/PeaksAwayFromCusp",
    "Lib/General/LinearAlgebra/BlockEmbeddings", "Lib/LocalGL/Green/LabelCharacters",
    "Lib/SiegelWeil/Formula/LagrangianZeroTerms", "Lib/SiegelWeil/Reproduction",
    "Lib/SiegelWeil/Tower/FiniteTateIntegral", "Lib/Weil/CompactLift/DefiniteThetaLift",
    "Lib/Weil/DualPair/HolomorphicData", "Lib/Weil/Periods/DescentVanishing",
    "New/Congruences/GaloisRepresentations/SelmerHypotheses", "New/Derivatives/Sharpness/BoundAttained",
    "New/Determinant/Chain/NormOfChain", "New/Determinant/Exchange/ExplicitMatching",
    "New/Determinant/Exchange/MatchingPartners", "New/Determinant/Norms/AdjointThetaLift",
    "New/Determinant/Norms/VectorKernel", "New/Determinant/Twist/FitTwists",
    "New/Spanning/SecondMoment/SpanningTheorem", "New/UpperBound/Divisibility/ChainValuation",
    "New/UpperBound/Kernels/DefiniteKernelSize", "New/UpperBound/Kernels/JetConjugatesAndBounds",
    "New/UpperBound/Objects/AuxiliaryPair", "New/UpperBound/Objects/Rows", "New/UpperBound/Size/Estimates",
    "New/UpperBound/Size/ShortColumns",
]


def build():
    return topic.folder_poster(ID, FOLDER, EXPECTED, OUTSIDE)
