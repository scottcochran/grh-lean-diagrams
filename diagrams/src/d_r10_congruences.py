"""R10 — `New/Congruences`, section by section: the 6 sections the guide gives the folder, each a card with its
files, a table of the import lines between the sections, and the files outside the folder that its files import.

The folder has 53 files, too many for a card each (PLAN.md, Phase 4). Its title, its sections and every count
on the poster are read from `GUIDE.md`, `CONTENTS.md` and the import lines when it is built
(topic.section_poster); this module records the three values the build compares with the files."""
import topic

ID, SLUG = "R10", "congruences"
FOLDER = "New/Congruences"

# The sections, each by the subfolder or file `GUIDE.md` names for it, in the guide's order, with its files.
FILES = {
    "FitTwistsExist": 1,
    "GaloisRepresentations": 5,
    "FirstOrder": 15,
    "Selmer": 16,
    "LocalLoss": 5,
    "Lifting": 11,
}
# The `import` lines between sections: importing section -> {imported section: how many lines}. Imports inside a
# section are not counted here. The build fails if the files give other counts.
IMPORTS = {
    "FitTwistsExist": {"FirstOrder": 1, "GaloisRepresentations": 1, "Selmer": 1},
    "GaloisRepresentations": {"LocalLoss": 1, "Selmer": 1},
    "FirstOrder": {"GaloisRepresentations": 3, "LocalLoss": 4, "Selmer": 1},
    "Selmer": {"FirstOrder": 1, "GaloisRepresentations": 2, "LocalLoss": 1},
    "LocalLoss": {"GaloisRepresentations": 1, "Lifting": 1},
    "Lifting": {},
}
# The files outside the folder that its files import. The build fails if they import others.
OUTSIDE = [
    "Lib/ClassField/GaloisCohomology/TameSelmerCocycles", "Lib/ClassField/Global/CMSplittingCharacters",
    "Lib/ClassField/Global/Chebotarev", "Lib/ClassField/Global/ExistenceTheorem",
    "Lib/ClassField/GreenbergWiles/Relations", "Lib/ClassField/GreenbergWiles/RelationsModL",
    "Lib/ClassField/GreenbergWiles/SelmerLevels", "Lib/Cyclotomic/OddSha",
    "Lib/GaloisRep/LocalGlobal/IwahoriCompatibility", "Lib/GaloisRep/LocalGlobal/LabelCompatibility",
    "Lib/GaloisRep/Main/AttachedRepresentations", "Lib/GaloisRep/Main/Defs",
    "Lib/GaloisRep/Main/DivisibleSelmerModules", "Lib/GaloisRep/Main/LocalConditions",
    "Lib/GaloisRep/TaylorWiles", "Lib/General/Algebra/BlockFittingBound",
    "Lib/General/Algebra/IntegralPowerSeries", "Lib/General/Algebra/SeriesBounds",
    "Lib/General/Algebra/SharpMinors", "Lib/General/LinearAlgebra/Eigenvalues",
    "Lib/General/LinearAlgebra/MatrixNormBounds", "Lib/General/NumberTheory/CoefficientInclusion",
    "Lib/General/NumberTheory/CoefficientRings", "Lib/General/NumberTheory/FrobeniusOrbits",
    "Lib/General/NumberTheory/GaussValuation", "Lib/General/NumberTheory/LargeResidueField",
    "Lib/General/NumberTheory/PadicLimitsValuation", "Lib/LocalGL/SphericalChainLemma",
    "Lib/PadicHodge/BlochKato", "Lib/PadicHodge/Kisin/FrameTheorem", "Lib/Weil/Unramified/HeckeGL",
    "New/Determinant/Chain/NormOfChain", "New/OneLift/ComparisonOperator/ExchangeData",
    "New/OneLift/ComparisonOperator/ThreeExchanges", "New/OneLift/FalseLifts/BottomOfTower",
    "New/OneLift/HeckeValues/AlgebraicPartIntegrality", "New/OneLift/HeckeValues/CentralAction",
    "New/OneLift/HeckeValues/PeriodAtOne", "New/OneLift/HeckeValues/TwistedRatio", "New/OneLift/TestedForms",
    "New/Reduction/Data/AdmissibleData", "New/Reduction/Data/Magnitudes",
    "New/Spanning/SecondMoment/SpanningTheorem", "New/UpperBound/Objects/Rows",
]


def build():
    return topic.section_poster(ID, FOLDER, FILES, IMPORTS, OUTSIDE)
