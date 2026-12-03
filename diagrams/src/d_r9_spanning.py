"""R9 — `New/Spanning`, section by section: the 7 sections the guide gives the folder, each a card with its
files, a table of the import lines between the sections, and the files outside the folder that its files import.

The folder has 91 files, too many for a card each (PLAN.md, Phase 4). Its title, its sections and every count
on the poster are read from `GUIDE.md`, `CONTENTS.md` and the import lines when it is built
(topic.section_poster); this module records the three values the build compares with the files."""
import topic

ID, SLUG = "R9", "spanning"
FOLDER = "New/Spanning"

# The sections, each by the subfolder or file `GUIDE.md` names for it, in the guide's order, with its files.
FILES = {
    "SecondMoment": 3,
    "Multiplicities": 2,
    "Bessel": 12,
    "Unfolding": 19,
    "RemainingTerms": 23,
    "MainTerm": 10,
    "Frames": 22,
}
# The `import` lines between sections: importing section -> {imported section: how many lines}. Imports inside a
# section are not counted here. The build fails if the files give other counts.
IMPORTS = {
    "SecondMoment": {"MainTerm": 1, "Multiplicities": 1, "Unfolding": 2},
    "Multiplicities": {},
    "Bessel": {"Frames": 1, "MainTerm": 1, "Unfolding": 2},
    "Unfolding": {"Bessel": 4, "MainTerm": 1, "RemainingTerms": 4, "SecondMoment": 2},
    "RemainingTerms": {"Bessel": 1, "Unfolding": 11},
    "MainTerm": {"Frames": 5, "RemainingTerms": 3, "Unfolding": 3},
    "Frames": {"Bessel": 3, "MainTerm": 1, "Unfolding": 2},
}
# The files outside the folder that its files import. The build fails if they import others.
OUTSIDE = [
    "Lib/Adelic/Adeles/LocalFactors", "Lib/Adelic/Adeles/SemilocalProducts",
    "Lib/Adelic/QuotientMeasure/MovingTheQuotient", "Lib/Adelic/QuotientMeasure/UnfoldingInStages",
    "Lib/Adelic/Reduction/DefiniteClassSums", "Lib/Adelic/TraceFormula/CuspidalComparison",
    "Lib/Adelic/TraceFormula/CuspidalType", "Lib/Adelic/TraceFormula/LevelAlgebra", "Lib/Adelic/Unitary/Defs",
    "Lib/Analytic/Primes", "Lib/CM/Sigma/Basic", "Lib/ClassField/HeckeL/EulerProduct",
    "Lib/Cohomology/Etale/Basic", "Lib/DiscreteSeries/Bessel/Basic", "Lib/DiscreteSeries/Bessel/FrameFibre",
    "Lib/DiscreteSeries/Bessel/SchurBound", "Lib/DiscreteSeries/Bessel/UnipotentHaarMeasure",
    "Lib/DiscreteSeries/Bruhat/BigCell", "Lib/DiscreteSeries/Bruhat/ComplexPlace",
    "Lib/DiscreteSeries/Bruhat/FloorFibre", "Lib/DiscreteSeries/Bruhat/FloorGroups",
    "Lib/DiscreteSeries/Bruhat/FloorMeasures", "Lib/DiscreteSeries/Bruhat/FourierKernels",
    "Lib/DiscreteSeries/Bruhat/SphereFibres", "Lib/DiscreteSeries/Character/FormalDegree",
    "Lib/GLn/SchurModule/Basic", "Lib/General/Analysis/FiniteFourier",
    "Lib/General/Analysis/HolomorphicIntegrals", "Lib/General/Analysis/PackingAndSobolev",
    "Lib/General/Groups/BesselGroups", "Lib/General/Groups/IndexOfProduct",
    "Lib/General/LinearAlgebra/BlockEmbeddings", "Lib/General/LinearAlgebra/IntegralLattices",
    "Lib/General/LinearAlgebra/TensorChains", "Lib/General/Measure/IntegralOperators",
    "Lib/General/NumberTheory/LatticeCovolumes", "Lib/Shimura/HeckeTower/HeckeData",
    "Lib/Shimura/Uniformisation/HolomorphicFamilies", "Lib/SiegelWeil/Mass",
    "Lib/SiegelWeil/OneVector/SiegelClassSum", "Lib/SiegelWeil/OneVector/StandardQuadrics",
    "Lib/Weil/Construction/HeisenbergModel", "Lib/Weil/Periods/Equivariant", "Lib/Weil/Periods/Grading",
    "Lib/Weil/Periods/RealAndFinitePoints", "New/Appendix/DiscreteSeries/PositionGroup",
    "New/Determinant/AuxiliaryForms/DeepLevelPoincarePeriod", "New/Determinant/AuxiliaryForms/RegularParameters",
    "New/Determinant/Norms/AdjointThetaLift", "New/UpperBound/Objects/LabelsAndIndexTypes",
    "New/UpperBound/Objects/PoincareMap", "New/UpperBound/Objects/Rows",
    "New/UpperBound/Seesaw/EdgePairEvaluation", "New/UpperBound/Size/ShortColumns",
]


def build():
    return topic.section_poster(ID, FOLDER, FILES, IMPORTS, OUTSIDE)
