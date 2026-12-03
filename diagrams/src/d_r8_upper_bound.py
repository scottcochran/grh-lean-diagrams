"""R8 — `New/UpperBound`, section by section: the 6 sections the guide gives the folder, each a card with its
files, a table of the import lines between the sections, and the files outside the folder that its files import.

The folder has 55 files, too many for a card each (PLAN.md, Phase 4). Its title, its sections and every count
on the poster are read from `GUIDE.md`, `CONTENTS.md` and the import lines when it is built
(topic.section_poster); this module records the three values the build compares with the files."""
import topic

ID, SLUG = "R8", "upper-bound"
FOLDER = "New/UpperBound"

# The sections, each by the subfolder or file `GUIDE.md` names for it, in the guide's order, with its files.
FILES = {
    "Kernels": 3,
    "Objects": 12,
    "Seesaw": 15,
    "Divisibility": 11,
    "Size": 4,
    "ElementaryDivisors": 10,
}
# The `import` lines between sections: importing section -> {imported section: how many lines}. Imports inside a
# section are not counted here. The build fails if the files give other counts.
IMPORTS = {
    "Kernels": {"Seesaw": 1},
    "Objects": {"Divisibility": 1, "Seesaw": 2},
    "Seesaw": {"Divisibility": 1, "Objects": 4, "Size": 1},
    "Divisibility": {"ElementaryDivisors": 1, "Kernels": 1, "Objects": 3, "Size": 1},
    "Size": {"Divisibility": 1, "Kernels": 1, "Objects": 2},
    "ElementaryDivisors": {},
}
# The files outside the folder that its files import. The build fails if they import others.
OUTSIDE = [
    "Lib/Adelic/AutomorphicForms/AutomorphicAsAlgebraic", "Lib/Adelic/AutomorphicForms/PAdicGauge", "Lib/Base",
    "Lib/CM/FormalGroup/PrimeNotation", "Lib/ClassField/Avatar/HeckeBaseChange",
    "Lib/ClassField/HeckeCharacter/AlgebraicValues", "Lib/ClassField/HeckeCharacter/SplitTameCharacters",
    "Lib/ClassField/HeckeCharacter/TameModulus", "Lib/DiscreteSeries/Bruhat/ComplexPlace",
    "Lib/DiscreteSeries/Theta/BlockRule", "Lib/GLn/Branching/IntegralMap", "Lib/GLn/Dual",
    "Lib/GLn/SchurModule/Basic", "Lib/General/Algebra/LevelModulus",
    "Lib/General/Algebra/MultivariatePolynomials", "Lib/General/Groups/BesselGroups",
    "Lib/General/LinearAlgebra/BlockEmbeddings", "Lib/General/LinearAlgebra/HermiteForm",
    "Lib/General/LinearAlgebra/TensorChains", "Lib/General/Measure/IntegralOperators",
    "Lib/LocalGL/Green/CuspidalFunctions", "Lib/LocalGL/Green/HallAlgebra", "Lib/LocalGL/Green/LabelCharacters",
    "Lib/Shimura/HeckeTower/HeckeData", "Lib/Weil/CompactLift/ThetaKernelDefs", "Lib/Weil/DualPair/FiniteAction",
    "Lib/Weil/DualPair/GaloisLaw", "Lib/Weil/DualPair/KernelLaws", "Lib/Weil/DualPair/TwoEdges",
    "Lib/Weil/DualPair/WeilAction", "Lib/Weil/Lift", "Lib/Weil/MixedModel/AdaptedSplitting",
    "Lib/Weil/Periods/BesselIntegral", "Lib/Weil/Periods/ConstantTerm", "Lib/Weil/Periods/GradedLattice",
    "Lib/Weil/Periods/LatticeBounds", "Lib/Weil/Periods/PointLattice", "Lib/Weil/Periods/StringPowers",
    "Lib/Weil/Periods/Unfolding", "Lib/Weil/Seesaw", "Lib/Weil/Unramified/HeckeTransfer",
    "New/Derivatives/Divisibility/Count", "New/Derivatives/Sharpness/NearPairs",
    "New/Derivatives/Vacuum/Divisibility", "New/Derivatives/Vacuum/ShortVectors",
    "New/OneLift/ComparisonOperator/DeterminantProducts", "New/OneLift/ComparisonOperator/ExchangeData",
    "New/Reduction/Data/LevelAndTwists", "New/Reduction/Data/Sizes", "New/Reduction/Lattices/Colength",
    "New/Reduction/PrimeSums", "New/Spanning/RemainingTerms/Box", "New/Spanning/Unfolding/Climbing",
    "New/Spanning/Unfolding/FillingAdmissible",
]


def build():
    return topic.section_poster(ID, FOLDER, FILES, IMPORTS, OUTSIDE)
