"""R3 — The theorem and its reduction, file by file: the seventeen files of New/Reduction and the three files above
them (New/Main, Statements, Main), each a card, laid out from their own import lines.

The folder is the first topic of the proof's guide and the frame of the whole: it states the data, the quantities
compared and the three theorems, proves the main inequality from them, and ends with the theorem. The proofs of the
three theorems are in the other folders, and enter here as imports: the table at the foot lists them."""
import topic

ID, SLUG = "R3", "reduction"
FOLDER = "New/Reduction"
ALSO = ["New/Main", "Statements", "Main"]

# The `import` lines between the drawn files, (imported, importer). The build fails if the files have others.
EXPECTED = [
    ("New/Main", "Main"),
    ("New/Reduction/Data/AdmissibleData", "New/Reduction/Data/Existence"),
    ("New/Reduction/Data/AdmissibleData", "New/Reduction/Data/Magnitudes"),
    ("New/Reduction/Data/Existence", "New/Reduction/OneSidedBound"),
    ("New/Reduction/Data/LevelAndTwists", "New/Reduction/Data/Sizes"),
    ("New/Reduction/Data/Sizes", "New/Reduction/PrimeSums"),
    ("New/Reduction/IntegralTargetForms", "New/Reduction/ShortAndEnough"),
    ("New/Reduction/Lattices/Colength", "New/Reduction/Lattices/TwistedLattice"),
    ("New/Reduction/Lattices/Heights", "New/Reduction/Lattices/TwistedLattice"),
    ("New/Reduction/Lattices/TwistedLattice", "New/Reduction/IntegralTargetForms"),
    ("New/Reduction/MainInequality", "New/Reduction/OneSidedBound"),
    ("New/Reduction/OneSidedBound", "New/Main"),
    ("New/Reduction/ShortAndEnough", "New/Reduction/MainInequality"),
    ("New/Reduction/Zeros/Criterion", "New/Reduction/OneSidedBound"),
    ("New/Reduction/Zeros/PrimeError", "New/Reduction/Data/AdmissibleData"),
    ("New/Reduction/Zeros/PrimeError", "New/Reduction/Zeros/Criterion"),
    ("New/Reduction/Zeros/PrimeError", "New/Reduction/Zeros/PrimeNumberTheorem"),
    ("New/Reduction/Zeros/PrimeNumberTheorem", "New/Reduction/OneSidedBound"),
    ("Statements", "New/Reduction/OneSidedBound"),
]
# The files outside the folder that the drawn files import. The build fails if they import others.
OUTSIDE = [
    "Lib/Analytic/EntireLFunction", "Lib/Analytic/Landau", "Lib/Analytic/PrimeNumberTheorem/Tauberian",
    "Lib/Analytic/PrimeNumberTheorem/ZeroFreeRegion", "Lib/Analytic/Primes", "Lib/Analytic/QuadraticTwist",
    "Lib/ClassField/HeckeCharacter/SplitTameCharacters", "Lib/ClassField/Places/DecompositionCyclotomic",
    "Lib/General/Algebra/FittingIdealsAndLengths", "Lib/General/LinearAlgebra/GramDeterminant",
    "Lib/General/NumberTheory/ImaginaryQuadraticField", "Lib/General/NumberTheory/PadicLimitsValuation",
    "New/Derivatives/Field/ChosenPlaces", "New/Derivatives/Vacuum/IntegralVacuum",
    "New/Determinant/Chain/NormOfChain", "New/Determinant/Twist/LongForms",
    "New/Spanning/SecondMoment/SpanningTheorem", "New/UpperBound/Divisibility/LocalDivisibility",
    "New/UpperBound/Seesaw/SeesawIdentity", "New/UpperBound/Size/ArchimedeanSize",
]


def build():
    return topic.build(
        ID, FOLDER, ALSO, EXPECTED, OUTSIDE,
        "The theorem and its reduction, file by file: the files of `New/Reduction`, and the three files above them",
        "`New/Reduction` is the first topic of the proof's guide: it reduces the theorem to a one-sided bound for "
        "a sum over primes, fixes the data, states the three theorems A, B and C and proves the main inequality "
        "from them. This diagram draws its files and the three at the top of the tree, `New/Main`, `Statements` "
        "and `Main`, one card each, in the order their `import` lines give. The proofs of the three theorems are "
        "in the other folders and come in as imports, listed at the foot; diagram R1 draws the declarations of the "
        "last step, and R2 the folders. **No Lean was built** for this diagram: an arrow is an `import` line, "
        "which says that a file may use another, not what it uses, and a card says what a file's head and its "
        "last theorem state, not that anything is proved.",
        [("box", "blue", "`New/Reduction`"), ("box", "amber", "`New/Main`, `Statements`, `Main`")])
