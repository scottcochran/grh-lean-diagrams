"""R7 — `New/Appendix`, file by file: the 9 files of the folder, each a card, laid out from their own import
lines, with the files outside the folder that they import.

The folder is one of the eight of the argument. Its title, its sections and every count in the subtitle are read
from `GUIDE.md` and the import lines when the poster is built (topic.folder_poster); this module records the two
lists the build compares with the files."""
import topic

ID, SLUG = "R7", "appendix"
FOLDER = "New/Appendix"

# The `import` lines between the drawn files, (imported, importer). The build fails if the files have others.
EXPECTED = [
    ("New/Appendix/DiscreteSeries/GaussianShape", "New/Appendix/DiscreteSeries/Periods"),
    ("New/Appendix/DiscreteSeries/Localization", "New/Appendix/DiscreteSeries/Periods"),
    ("New/Appendix/DiscreteSeries/MinorSecondOrder", "New/Appendix/DiscreteSeries/OneMinor"),
    ("New/Appendix/DiscreteSeries/OneMinor", "New/Appendix/DiscreteSeries/GaussianShape"),
    ("New/Appendix/DiscreteSeries/Periods", "New/Appendix/DiscreteSeries/PositionGroup"),
    ("New/Appendix/DiscreteSeries/Positions", "New/Appendix/DiscreteSeries/StationaryPosition"),
    ("New/Appendix/DiscreteSeries/StationaryPosition", "New/Appendix/DiscreteSeries/PositionGroup"),
    ("New/Appendix/DiscreteSeries/SteepParameters", "New/Appendix/DiscreteSeries/Localization"),
    ("New/Appendix/DiscreteSeries/SteepParameters", "New/Appendix/DiscreteSeries/Positions"),
]
# The files outside the folder that the drawn files import. The build fails if they import others.
OUTSIDE = [
    "Lib/Adelic/Witt/WittTheorem", "Lib/DiscreteSeries/FlenstedJensen/CasimirEigenfunction",
    "Lib/DiscreteSeries/FlenstedJensen/SquareIntegrability", "Lib/General/Algebra/ResidueSums",
    "Lib/General/LinearAlgebra/BlockEmbeddings", "Lib/General/LinearAlgebra/MatricesNearIdentity",
    "Lib/Shimura/Uniformisation/HolomorphicFamilies",
]


def build():
    return topic.folder_poster(ID, FOLDER, EXPECTED, OUTSIDE)
