from asyncio.windows_events import NULL
import mysql.connector as mc
mydb=mc.connect(host="localhost",user="root",password="root")
mycursor=mydb.cursor()
mycursor.execute("CREATE DATABASE Project")
mycursor.execute("USE Project")
mycursor.execute("""
CREATE TABLE jee_math_syllabus (
    chapter_no INT PRIMARY KEY,
    chapter_name VARCHAR(100),
    days_required INT
);
""")
mycursor.execute("""
INSERT INTO jee_math_syllabus (chapter_no, chapter_name, days_required) VALUES
(1, 'Basic of Mathematics', NULL),
(2, 'Quadratic Equation', NULL),
(3, 'Complex Number', NULL),
(4, 'Sequences and Series', NULL),
(5, 'Permutation Combination', NULL),
(6, 'Binomial Theorem', NULL),
(7, 'Mathematical Reasoning',  NULL),
(8, 'Statistics', NULL),
(9, 'Matrices', NULL),
(10, 'Determinants', NULL),
(11, 'Probability', NULL),
(12, 'Sets and Relations', NULL),
(13, 'Functions', NULL),
(14, 'Limits', NULL),
(15, 'Continuity and Differentiability', NULL),
(16, 'Differentiation', NULL),
(17, 'Application of Derivatives', NULL),
(18, 'Indefinite Integration', NULL),
(19, 'Definite Integration', NULL),
(20, 'Area Under Curves', NULL),
(21, 'Differential Equations', NULL),
(22, 'Straight Lines', NULL),
(23, 'Circle', NULL),
(24, 'Parabola', NULL),
(25, 'Ellipse', NULL),
(26, 'Hyperbola', NULL),
(27, 'Trigonometric Ratios & Identities', NULL),
(28, 'Trigonometric Equations', NULL),
(29, 'Inverse Trigonometric Functions', NULL),
(30, 'Heights and Distances', NULL),
(31, 'Properties of Triangles', NULL),
(32, 'Vector Algebra', NULL),
(33, 'Three Dimensional Geometry', NULL);
""")
mydb.commit()
mycursor.execute("SELECT * FROM jee_math_syllabus")
mycursor.execute("""
CREATE TABLE jee_physics_syllabus (
    chapter_no INT PRIMARY KEY,
    chapter_name VARCHAR(100),
    days_required INT
);
""")
mycursor.execute("""INSERT INTO jee_physics_syllabus (chapter_no, chapter_name, days_required) VALUES
(1, 'Mathematics in Physics', NULL),
(2, 'Units and Dimensions', NULL),
(3, 'Motion In One Dimension', NULL),
(4, 'Motion In Two Dimensions', NULL),
(5, 'Laws of Motion', NULL),
(6, 'Work Power Energy', NULL),
(7, 'Center of Mass Momentum and Collision', NULL),
(8, 'Rotational Motion', NULL),
(9, 'Gravitation', NULL),
(10, 'Mechanical Properties of Solids', NULL),
(11, 'Mechanical Properties of Fluids', NULL),
(12, 'Oscillations', NULL),
(13, 'Waves and Sound', NULL),
(14, 'Thermal Properties of Matter', NULL),
(15, 'Thermodynamics', NULL),
(16, 'Kinetic Theory of Gases', NULL),
(17, 'Electrostatics', NULL),
(18, 'Capacitance', NULL),
(19, 'Current Electricity', NULL),
(20, 'Magnetic Properties of Matter', NULL),
(21, 'Magnetic Effects of Current', NULL),
(22, 'Electromagnetic Induction', NULL),
(23, 'Alternating Current', NULL),
(24, 'Ray Optics', NULL),
(25, 'Wave Optics', NULL),
(26, 'Dual Nature of Matter', NULL),
(27, 'Atomic Physics', NULL),
(28, 'Nuclear Physics', NULL),
(29, 'Electromagnetic Waves', NULL),
(30, 'Semiconductors', NULL),
(31, 'Communication System', NULL),
(32, 'Experimental Physic', NULL);""")
mydb.commit()
mycursor.execute("SELECT * FROM jee_physics_syllabus")
for i in mycursor:
    print(i)    
mycursor.execute("""
CREATE TABLE jee_chemistry_syllabus (
    chapter_no INT PRIMARY KEY,
    chapter_name VARCHAR(100),
    days_required INT
);
""")

mycursor.execute("""INSERT INTO jee_chemistry_syllabus (chapter_no, chapter_name, days_required) VALUES
(1, 'Some Basic Concepts of Chemistry', NULL),
(2, 'Structure of Atom', NULL),
(3, 'States of Matter', NULL),
(4, 'Thermodynamics (C)', NULL),
(5, 'Chemical Equilibrium', NULL),
(6, 'Ionic Equilibrium', NULL),
(7, 'Redox Reactions', NULL),
(8, 'Solid State', NULL),
(9, 'Solutions', NULL),
(10, 'Electrochemistry', NULL),
(11, 'Chemical Kinetics', NULL),
(12, 'Surface Chemistry', NULL),
(13, 'Classification of Elements and Periodicity in Properties', NULL),
(14, 'Chemical Bonding and Molecular Structure', NULL),
(15, 'Hydrogen', NULL),
(16, 's Block Elements', NULL),
(17, 'General Principles and Processes of Isolation of Metals', NULL),
(18, 'p Block Elements (Group 13 & 14)', NULL),
(19, 'p Block Elements (Group 15, 16, 17 & 18)', NULL),
(20, 'd and f Block Elements', NULL),
(21, 'Coordination Compounds', NULL),
(22, 'Practical Chemistry', NULL),
(23, 'General Organic Chemistry', NULL),
(24, 'Hydrocarbons', NULL),
(25, 'Environmental Chemistry', NULL),
(26, 'Haloalkanes and Haloarenes', NULL),
(27, 'Alcohols Phenols and Ethers', NULL),
(28, 'Aldehydes and Ketones', NULL),
(29, 'Carboxylic Acid Derivatives', NULL),
(30, 'Amines', NULL),
(31, 'Biomolecules', NULL),
(32, 'Polymers', NULL),
(33, 'Chemistry in Everyday Life', NULL);""")
mydb.commit()   
mycursor.execute("SELECT * FROM jee_chemistry_syllabus")
for i in mycursor:
    print(i)

mycursor.execute("""CREATE TABLE jee_study_plan (
    Week INT PRIMARY KEY,
    Maths VARCHAR(255),
    Physics VARCHAR(255),
    Chemistry VARCHAR(255),
    Weightage VARCHAR(50)
);""")
mycursor.execute("""INSERT INTO jee_study_plan (Week, Maths, Physics, Chemistry, Weightage) VALUES
(1, 'Basic of Mathematics', 'Mathematics in Physics', 'Some Basic Concepts of Chemistry', '2 + 2 + 2'),
(2, 'Quadratic Equation', 'Units and Dimensions', 'Structure of Atom', '3 + 2 + 3'),
(3, 'Complex Number', 'Motion In One Dimension', 'States of Matter', '2 + 2 + 2'),
(4, 'Sequences and Series', 'Motion In Two Dimensions', 'Thermodynamics (C)', '3 + 2 + 2'),
(5, 'Permutation Combination',' Laws of Motion', 'Chemical Equilibrium', '2 + 3 + 3'),
(6, 'Binomial Theorem', 'Work Power Energy', 'Ionic Equilibrium', '2 + 2 + 2'),
(7, 'Mathematical Reasoning', 'Center of Mass Momentum and Collision', 'Redox Reactions', '1 + 3 + 2'),
(8, 'Statistics', 'Rotational Motion', 'Solid State', '1 + 3 + 2'),
(9, 'Matrices', 'Gravitation', 'Solutions', '2 + 2 + 3'),
(10, 'Determinants', 'Mechanical Properties of Solids', 'Electrochemistry', '2 + 2 + 3'),
(11, 'Probability', 'Mechanical Properties of Fluids', 'Chemical Kinetics', '2 + 2 + 3'),
(12, 'Sets and Relations', 'Oscillations', 'Surface Chemistry', '2 + 3 + 2'),
(13, 'Functions', 'Waves and Sound', 'Classification of Elements and Periodicity in Properties', '2 + 2 + 2'),
(14, 'Limits', 'Thermal Properties of Matter', 'Chemical Bonding and Molecular Structure', '2 + 2 + 3'),
(15, 'Continuity and Differentiability', 'Thermodynamics', 'Hydrogen', '3 + 2 + 1'),
(16, 'Differentiation', 'Kinetic Theory of Gases', 's Block Elements', '2 + 2 + 2'),
(17, 'Application of Derivatives', 'Electrostatics', 'General Principles and Processes of Isolation of Metals', '3 + 3 + 2'),
(18, 'Indefinite Integration', 'Capacitance', 'p Block Elements (Group 13 & 14)', '2 + 2 + 2'),
(19, 'Definite Integration', 'Current Electricity', 'p Block Elements (Group 15, 16, 17 & 18)', '2 + 3 + 3'),
(20, 'Area Under Curves', 'Magnetic Properties of Matter', 'd and f Block Elements', '2 + 2 + 3'),
(21, 'Differential Equations', 'Magnetic Effects of Current', 'Coordination Compounds', '2 + 3 + 3'),
(22, 'Straight Lines', 'Electromagnetic Induction', 'Practical Chemistry', '2 + 3 + 2'),
(23, 'Circle', 'Alternating Current', 'General Organic Chemistry', '2 + 2 + 3'),
(24, 'Parabola', 'Ray Optics', 'Hydrocarbons', '2 + 3 + 3'),
(25, 'Ellipse', 'Wave Optics', 'Environmental Chemistry', '2 + 2 + 2'),
(26, 'Hyperbola', 'Dual Nature of Matter', 'Haloalkanes and Haloarenes', '2 + 2 + 2'),
(27, 'Trigonometric Ratios & Identities', 'Atomic Physics', 'Alcohols Phenols and Ethers', '2 + 2 + 2'),
(28, 'Trigonometric Equations', 'Nuclear Physics', 'Aldehydes and Ketones', '2 + 2 + 2'),
(29, 'Inverse Trigonometric Functions', 'Electromagnetic Waves', 'Carboxylic Acid Derivatives', '2 + 2 + 2'),
(30, 'Heights and Distances', 'Semiconductors', 'Amines', '1 + 2 + 2'),
(31, 'Properties of Triangles', 'Communication System', 'Biomolecules', '1 + 2 + 2'),
(32, 'Vector Algebra', 'Experimental Physics', 'Polymers', '2 + 2 + 2'),
(33, 'Three Dimensional Geometry', NULL, 'Chemistry in Everyday Life', '2 + NULL + 2');""")
mydb.commit()
mycursor.execute("SELECT * FROM jee_study_plan")
for i in mycursor:
    print(i)    
mydb.execute("""CREATE TABLE basic_of_mathematics (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));")
CREATE TABLE quadratic_equation (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE complex_number (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE sequences_and_series (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE permutation_combination (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE binomial_theorem (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE mathematical_reasoning (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE statistics (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE matrices (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE determinants (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE probability (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE sets_and_relations (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE functions (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE limits (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE continuity_and_differentiability (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE differentiation (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE application_of_derivatives (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE indefinite_integration (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE definite_integration (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE area_under_curves (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE differential_equations (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE straight_lines (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE circle (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE parabola (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE ellipse (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE hyperbola (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE trigonometric_ratios_and_identities (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE trigonometric_equations (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE inverse_trigonometric_functions (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE heights_and_distances (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE properties_of_triangles (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE vector_algebra (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE three_dimensional_geometry (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));""")
mydb.commit()
mycursor.execute("""CREATE TABLE mathematics_in_physics (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE units_and_dimensions (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE motion_in_one_dimension (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE motion_in_two_dimensions (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE laws_of_motion (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE work_power_energy (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE center_of_mass_momentum_and_collision (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE rotational_motion (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE gravitation (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE mechanical_properties_of_solids (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE mechanical_properties_of_fluids (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE oscillations (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE waves_and_sound (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE thermal_properties_of_matter (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE thermodynamics (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE kinetic_theory_of_gases (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE electrostatics (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE capacitance (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE current_electricity (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE magnetic_properties_of_matter (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE magnetic_effects_of_current (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE electromagnetic_induction (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE alternating_current (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE ray_optics (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE wave_optics (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE dual_nature_of_matter (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE atomic_physics (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE nuclear_physics (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE electromagnetic_waves (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE semiconductors (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE communication_system (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE experimental_physic (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));""")
mydb.commit()

mycursor.execute("""CREATE TABLE some_basic_concepts_of_chemistry (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE structure_of_atom (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE states_of_matter (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE thermodynamics_c (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE chemical_equilibrium (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE ionic_equilibrium (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE redox_reactions (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE solid_state (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE solutions (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE electrochemistry (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE chemical_kinetics (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE surface_chemistry (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE classification_of_elements_and_periodicity_in_properties (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE chemical_bonding_and_molecular_structure (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE hydrogen (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE s_block_elements (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE general_principles_and_processes_of_isolation_of_metals (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE p_block_elements_group_13_14 (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE p_block_elements_group_15_16_17_18 (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE d_and_f_block_elements (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE coordination_compounds (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE practical_chemistry (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE general_organic_chemistry (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE hydrocarbons (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE environmental_chemistry (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE haloalkanes_and_haloarenes (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE alcohols_phenols_and_ethers (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE aldehydes_and_ketones (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE carboxylic_acid_derivatives (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE amines (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE biomolecules (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE polymers (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));
CREATE TABLE chemistry_in_everyday_life (sno INT PRIMARY KEY, topics VARCHAR(255), weightage VARCHAR(50));""")
mydb.commit()
mycursor.execute("""
INSERT INTO basic_of_mathematics (sno, topics, weightage) VALUES
(1, 'Logarithm', NULL),
(2, 'Inequalities', NULL);""")
mydb.commit()
mycursor.execute("""
INSERT INTO quadratic_equation (sno, topics, weightage) VALUES
(1, 'Relation between Roots and Coefficients', 'High'),
(2, 'Graph and Sign of Quadratic', NULL),
(3, 'Range of Quadratic Function', NULL),
(4, 'Common Roots', NULL),
(5, 'Location of Roots', NULL),
(6, 'N degree equation', 'High');""")
mydb.commit()
mycursor.execute("""
INSERT INTO complex_number (sno, topics, weightage) VALUES
(1, 'Power of iota', NULL),
(2, 'Algebra of complex numbers', NULL),
(3, 'Conjugate, modulus and argument', 'High'),
(4, 'Euler Form and De Moivres Theorem', 'High'),
(5, 'Cube Root of Unity', 'High'),
(6, 'Locus Based on Distance Formula', NULL),
(7, 'Geometry of Complex Number', 'High'),
(8, 'Rotation Theorem', NULL),
(9, 'nth roots of unity', NULL);""")
mydb.commit()
mycursor.execute("""
INSERT INTO permutation_combination (sno, topics, weightage) VALUES
(1, 'Factorial', NULL),
(2, 'Permutation', 'High'),
(3, 'Combination', 'High'),
(4, 'Arrangement under Constraint', 'High'),
(5, 'Selection of one or more item', 'High'),
(6, 'Division and Distribution of Distinct Items', NULL),
(7, 'Division of Identical items', 'High'),
(8, 'Exponent of prime', NULL),
(9, 'Summation of Numbers', NULL),
(10, 'Geometric Permutation', NULL),
(11, 'Circular Permutation', NULL),
(12, 'Dearrangement', NULL);""")
mydb.commit()
mycursor.execute("""
INSERT INTO sequences_and_series (sno, topics, weightage) VALUES
(1, 'Arithmetic Progression', 'High'),
(2, 'Geometric Progression', 'High'),
(3, 'Mixed Question on AP and GP', 'High'),
(4, 'Means', NULL),
(5, 'Arithmetic Geometric Progression', 'High'),
(6, 'Summation of Series', 'High'),
(7, 'Inequalities', NULL);""")
mydb.commit()
mycursor.execute("""
INSERT INTO binomial_theorem (sno, topics, weightage) VALUES
(1, 'Terms of Binomial Expansion', 'High'),
(2, 'Remainder and Divisibility Problems', 'High'),
(3, 'Comparison between two numbers', NULL),
(4, 'Integral and Fractional Part of a Number', NULL),
(5, 'Properties of Binomial Coefficients', 'High'),
(6, 'Sum of Series', 'High'),
(7, 'Series involving Product of Coefficients', 'High'),
(8, 'Multinomial Theorem', NULL),
(9, 'Binomial Theorem for Negative Index', NULL);""")
mydb.commit()
mycursor.execute("""
INSERT INTO trigonometric_ratios_and_identities (sno, topics, weightage) VALUES
(1, 'Basic Identities & T Ratios', NULL),
(2, 'Sum and Difference & Multiple angle Formula', 'High'),
(3, 'T-Ratios of Multiple & sub multiple angles', NULL),
(4, 'Transformation Formulas', NULL),
(5, 'Maximum and Minimum Values', NULL),
(6, 'Trigonometric Series', NULL);""")
mydb.commit()
mycursor.execute("""
INSERT INTO trigonometric_equations (sno, topics, weightage) VALUES
(1, 'Solving Trigonometric Equation', 'High'),
(2, 'Solving Trigonometric Inequalities', NULL);""")
mydb.commit()
mycursor.execute("""
INSERT INTO straight_lines (sno, topics, weightage) VALUES
(1, 'Coordinate System', 'High'),
(2, 'Basic Forms of Straight Line', 'High'),
(3, 'Position of a point', NULL),
(4, 'Angle between Lines', NULL),
(5, 'Derived Forms of Line', NULL),
(6, 'Point and Line', 'High'),
(7, 'Concurrency & Family of Lines', NULL),
(8, 'Angle bisector', NULL),
(9, 'Locus', 'High'),
(10, 'Pair of Lines', NULL);""")
mydb.commit()
mycursor.execute("""
CREATE TABLE circle (
    sno INT PRIMARY KEY,
    topics VARCHAR(255),
    weightage VARCHAR(50)
);
""")
mycursor.execute("""
INSERT INTO circle (sno, topics, weightage) VALUES
(1, 'General Equation of 2nd degree curve', NULL),
(2, 'Equation of Circle & its intercept', 'High'),
(3, 'Position of point', NULL),
(4, 'line and circle', 'High'),
(5, 'Tangent to circle', 'High'),
(6, 'Pair of Tangents', 'High'),
(7, 'Common Tangents', NULL),
(8, 'Chord of Contact', NULL),
(9, 'Chord with given Middle Point', NULL),
(10, 'Intersection of Circles', 'High'),
(11, 'Common Chord', NULL),
(12, 'Family of Circle', NULL),
(13, 'Locus', 'High');
""")
mydb.commit()
mycursor.execute("""
CREATE TABLE parabola (
    sno INT PRIMARY KEY,
    topics VARCHAR(255),
    weightage VARCHAR(50)
);
""")
mycursor.execute("""
INSERT INTO parabola (sno, topics, weightage) VALUES
(1, 'standard equation of parabola', 'High'),
(2, 'Chord of parabola', 'High'),
(3, 'Line and parabola', NULL),
(4, 'Tangent to Parabola', 'High'),
(5, 'Pair of Tangents', NULL),
(6, 'Properties of Tangent', NULL),
(7, 'Common Tangent', 'High'),
(8, 'Normal to Parabola', NULL),
(9, 'Chord of Contact', NULL),
(10, 'Chord with given Middle Point', NULL),
(11, 'Locus', NULL);
""")
mydb.commit()
mycursor.execute("""
CREATE TABLE ellipse (
    sno INT PRIMARY KEY,
    topics VARCHAR(255),
    weightage VARCHAR(50)
);
""")
mycursor.execute("""
INSERT INTO ellipse (sno, topics, weightage) VALUES
(1, 'Equation of Ellipse', 'High'),
(2, 'Position of point', NULL),
(3, 'Auxillary Circle', NULL),
(4, 'Line and ellipse', NULL),
(5, 'Chord of ellipse', NULL),
(6, 'Tangent to ellipse', 'High'),
(7, 'Pair of Tangents', NULL),
(8, 'Common Tangent', NULL),
(9, 'Normal to ellipse', NULL),
(10, 'Chord of Contact', NULL),
(11, 'Chord with given Middle Point', NULL),
(12, 'Locus', NULL),
(13, 'Reflection property', NULL);
""")
mydb.commit()
mycursor.execute("""
CREATE TABLE hyperbola (
    sno INT PRIMARY KEY,
    topics VARCHAR(255),
    weightage VARCHAR(50)
);
""")
mycursor.execute("""
INSERT INTO hyperbola (sno, topics, weightage) VALUES
(1, 'Mixed Questions of Ellipse and Hyperbola', 'High'),
(2, 'Equation of hyperbola', 'High'),
(3, 'Tangent to hyperbola', 'High'),
(4, 'Common Tangent', NULL),
(5, 'Normal to hyperbola', 'High'),
(6, 'Chord with given Middle Point', NULL),
(7, 'Locus', NULL),
(8, 'Rectangular hyperbola', NULL);
""")
mydb.commit()
mycursor.execute("""
INSERT INTO limits (sno, topics, weightage) VALUES
(1, 'Existance of Limit', NULL),
(2, 'Algebraic and Rational Limits', 'High'),
(3, 'Trigonometric and Inverse Trigonometric limits', 'High'),
(4, 'Exponential and logarithmic limits', NULL),
(5, 'Special Forms', 'High'),
(6, 'Miscellaneous', 'High');
""")
mydb.commit()

mycursor.execute("""
CREATE TABLE mathematical_reasoning (
    sno INT PRIMARY KEY,
    topics VARCHAR(255),
    weightage VARCHAR(50)
);
""")
mycursor.execute("""
INSERT INTO mathematical_reasoning (sno, topics, weightage) VALUES
(1, 'Mathematical Reasoning', 'High');
""")
mydb.commit()

mycursor.execute("""
CREATE TABLE statistics (
    sno INT PRIMARY KEY,
    topics VARCHAR(255),
    weightage VARCHAR(50)
);
""")
mycursor.execute("""
INSERT INTO statistics (sno, topics, weightage) VALUES
(1, 'Mean', NULL),
(2, 'Median', NULL),
(3, 'Measures of Dispersion', 'High'),
(4, 'Mean Square Deviation', NULL),
(5, 'Relation Between Variance and Mean Deviation', NULL);
""")
mydb.commit()

mycursor.execute("""
CREATE TABLE heights_and_distances (
    sno INT PRIMARY KEY,
    topics VARCHAR(255),
    weightage VARCHAR(50)
);
""")
mycursor.execute("""
INSERT INTO heights_and_distances (sno, topics, weightage) VALUES
(1, 'Heights and Distances', 'High');
""")
mydb.commit()

mycursor.execute("""
CREATE TABLE properties_of_triangles (
    sno INT PRIMARY KEY,
    topics VARCHAR(255),
    weightage VARCHAR(50)
);
""")
mycursor.execute("""
INSERT INTO properties_of_triangles (sno, topics, weightage) VALUES
(1, 'Sine Rule and its application', NULL),
(2, 'Cosine Rule and Projection Formula', NULL),
(3, 'Napiers Analogy, Area of Triangle & Half angle', NULL),
(4, 'Formulae', NULL),
(5, 'Circle Connected to Triangle', NULL);
""")

mycursor.execute("""
CREATE TABLE sets_and_relations (
    sno INT PRIMARY KEY,
    topics VARCHAR(255),
    weightage VARCHAR(50)
);
""")
mycursor.execute("""
INSERT INTO sets_and_relations (sno, topics, weightage) VALUES
(1, 'Questions on Venn Diagram', 'High'),
(2, 'Questions on number of relations and sets', 'High'),
(3, 'Questions on Symmetric Transitive and Reflexive Properties', 'High');
""")

mycursor.execute("""
CREATE TABLE matrices (
    sno INT PRIMARY KEY,
    topics VARCHAR(255),
    weightage VARCHAR(50)
);
""")
mycursor.execute("""
INSERT INTO matrices (sno, topics, weightage) VALUES
(1, 'Formation and Basic of Matrix', 'High'),
(2, 'Basic Algebra of Matrices', NULL),
(3, 'Symmetric & Skew Symmetric Matrices', NULL),
(4, 'Trace of a Matrix', NULL),
(5, 'Product of Matrices', 'High'),
(6, 'Adjoint and its Properties', 'High'),
(7, 'Inverse of a Matrix', 'High');
""")

mycursor.execute("""
CREATE TABLE determinants (
    sno INT PRIMARY KEY,
    topics VARCHAR(255),
    weightage VARCHAR(50)
);
""")
mycursor.execute("""
INSERT INTO determinants (sno, topics, weightage) VALUES
(1, 'Expansion of Determinants', 'High'),
(2, 'System of Linear Equations', 'High'),
(3, 'Differentiation and Integration of Determinants', NULL),
(4, 'Summation of Determinants', NULL),
(5, 'Miscellaneous', NULL);
""")

mycursor.execute("""
CREATE TABLE inverse_trigonometric_functions (
    sno INT PRIMARY KEY,
    topics VARCHAR(255),
    weightage VARCHAR(50)
);
""")
mycursor.execute("""
INSERT INTO inverse_trigonometric_functions (sno, topics, weightage) VALUES
(1, 'Principal Value and Basics', NULL),
(2, 'T inverse T property', NULL),
(3, 'Converting one Inverse T function to other Inverse T', NULL),
(4, 'Sum of complementary angles', NULL),
(5, 'Sum and difference of angles', 'High'),
(6, 'Multiple Angles', NULL),
(7, 'Infinite Series', NULL);
""")
mydb.commit()

mycursor.execute("""
CREATE TABLE functions (
    sno INT PRIMARY KEY,
    topics VARCHAR(255),
    weightage VARCHAR(50)
);
""")
mycursor.execute("""
INSERT INTO functions (sno, topics, weightage) VALUES
(1, 'Domain', 'High'),
(2, 'Range', 'High'),
(3, 'Odd and Even Functions', NULL),
(4, 'Composite Function', 'High'),
(5, 'Periodicity', NULL),
(6, 'Types of Function (Mapping)', 'High'),
(7, 'Inverse of a Function', NULL),
(8, 'Functional Equation', 'High'),
(9, 'Number of Solutions', NULL),
(10, 'Definition of Function', NULL);
""")
mydb.commit()

mycursor.execute("""
CREATE TABLE continuity_and_differentiability (
    sno INT PRIMARY KEY,
    topics VARCHAR(255),
    weightage VARCHAR(50)
);
""")
mycursor.execute("""
INSERT INTO continuity_and_differentiability (sno, topics, weightage) VALUES
(1, 'Continuity', 'High'),
(2, 'Differentiability', 'High');
""")

mycursor.execute("""
CREATE TABLE differentiation (
    sno INT PRIMARY KEY,
    topics VARCHAR(255),
    weightage VARCHAR(50)
);
""")
mycursor.execute("""
INSERT INTO differentiation (sno, topics, weightage) VALUES
(1, 'Differentiation of composite functions', NULL),
(2, 'Differentiation of implicit functions', NULL),
(3, 'Parametric differentiation', NULL),
(4, 'Logarithmic differentiation', NULL),
(5, 'Derivative of f(x) wrt g(x)', NULL),
(6, 'Differentiation of Inverse Trigonometric Functions', NULL),
(7, 'Derivative of function and its inverse', NULL),
(8, 'Higher order derivatives', NULL),
(9, 'Functional Equation', NULL);
""")

mycursor.execute("""
CREATE TABLE application_of_derivatives (
    sno INT PRIMARY KEY,
    topics VARCHAR(255),
    weightage VARCHAR(50)
);
""")
mycursor.execute("""
INSERT INTO application_of_derivatives (sno, topics, weightage) VALUES
(1, 'Maxima Minima', 'High'),
(2, 'Monotonicity', 'High'),
(3, 'Mean Value Theorem', 'High'),
(4, 'Rate Measure Error and Approximation', NULL),
(5, 'Tangent Normal', 'High');
""")

mycursor.execute("""
CREATE TABLE indefinite_integration (
    sno INT PRIMARY KEY,
    topics VARCHAR(255),
    weightage VARCHAR(50)
);
""")
mycursor.execute("""
INSERT INTO indefinite_integration (sno, topics, weightage) VALUES
(1, 'Fundamental of Indefinite Integration', NULL),
(2, 'Integration by Substitution', 'High'),
(3, 'Integration by Parts', 'High'),
(4, 'Integration using Partial Fraction', NULL);
""")

mycursor.execute("""
CREATE TABLE definite_integration (
    sno INT PRIMARY KEY,
    topics VARCHAR(255),
    weightage VARCHAR(50)
);
""")
mycursor.execute("""
INSERT INTO definite_integration (sno, topics, weightage) VALUES
(1, 'Basic Definite Integrals', NULL),
(2, 'Definite Integration by Substitution', 'High'),
(3, 'Definite Integration by Parts', 'High'),
(4, 'Properties of Definite Integration', 'High'),
(5, 'Properties of Periodic Functions', NULL),
(6, 'Leibnitz Rule of Differentiation', 'High'),
(7, 'Definite as Limit of Sum', NULL),
(8, 'Definite Integration by Reduction Formula', NULL),
(9, 'Properties Involving Inequalities', NULL),
(10, 'Miscellaneous', 'High');
""")

mycursor.execute("""
CREATE TABLE area_under_curves (
    sno INT PRIMARY KEY,
    topics VARCHAR(255),
    weightage VARCHAR(50)
);
""")
mycursor.execute("""
INSERT INTO area_under_curves (sno, topics, weightage) VALUES
(1, 'Area of Curve along axis', 'High'),
(2, 'Area bounded by two curves', 'High'),
(3, 'Area bounded by Miscellaneous Curves', 'High');
""")

mycursor.execute("""
CREATE TABLE differential_equations (
    sno INT PRIMARY KEY,
    topics VARCHAR(255),
    weightage VARCHAR(50)
);
""")
mycursor.execute("""
INSERT INTO differential_equations (sno, topics, weightage) VALUES
(1, 'Order and Degree', NULL),
(2, 'Formation of Differential Equation', NULL),
(3, 'Variable Separable Form', 'High'),
(4, 'Homogeneous DE', 'High'),
(5, 'Linear Differential Equation', 'High'),
(6, 'Exact Forms', 'High'),
(7, 'Applications of DE', 'High');
""")

mycursor.execute("""
CREATE TABLE vector_algebra (
    sno INT PRIMARY KEY,
    topics VARCHAR(255),
    weightage VARCHAR(50)
);
""")
mycursor.execute("""
INSERT INTO vector_algebra (sno, topics, weightage) VALUES
(1, 'Algebra of Vectors', 'High'),
(2, 'Product of 2 vectors', 'High'),
(3, 'Scalar Triple Product', 'High'),
(4, 'Vector Triple Product', 'High');
""")

mycursor.execute("""
CREATE TABLE three_dimensional_geometry (
    sno INT PRIMARY KEY,
    topics VARCHAR(255),
    weightage VARCHAR(50)
);
""")
mycursor.execute("""
INSERT INTO three_dimensional_geometry (sno, topics, weightage) VALUES
(1, 'Basics of point in 3 dimension', NULL),
(2, 'Direction Cosines and Direction Ratios', NULL),
(3, 'Line in Space', 'High'),
(4, 'Plane in Space', 'High'),
(5, 'Line and Plane', 'High');
""")

mycursor.execute("""
CREATE TABLE probability (
    sno INT PRIMARY KEY,
    topics VARCHAR(255),
    weightage VARCHAR(50)
);
""")
mycursor.execute("""
INSERT INTO probability (sno, topics, weightage) VALUES
(1, 'Classical Definition of Probability', 'High'),
(2, 'Addition and Subtraction Theorems', NULL),
(3, 'Conditional Probability and Multiplication Theorem', 'High'),
(4, 'Independent Events', 'High'),
(5, 'Total Probability', NULL),
(6, "Baye's Theorem", 'High'),
(7, 'Bernoulli Trial and Binomial Distribution', 'High'),
(8, 'Random Variable and its Probability Distribution', 'High'),
(9, 'Geometric Probability', NULL);
""")
mydb.commit()

mycursor.execute("""
INSERT INTO some_basic_concepts_of_chemistry (sno, topics, weightage) VALUES
(1, 'Laws of chemical combination', NULL),
(2, 'Mole concept', 'High'),
(3, 'Quantitative measures in chemical equations', 'High'),
(4, 'Concentration terms', 'High'),
(5, 'Significant Figures', NULL);
""")
mydb.commit()

mycursor.execute("""
INSERT INTO structure_of_atom (sno, topics, weightage) VALUES
(1, 'Atomic Models', NULL),
(2, 'Atomic Mass and Atomic Size', NULL),
(3, "Bohr's model", 'High'),
(4, 'Hydrogen spectrum', 'High'),
(5, 'Dual Behaviour of Matter and Heisenberg Uncertainty Principle', 'High'),
(6, 'Quantum mechanical model', 'High'),
(7, 'Electronic configuration', 'High');
""")
mydb.commit()

mycursor.execute("""
INSERT INTO classification_of_elements_and_periodicity_in_properties (sno, topics, weightage) VALUES
(1, 'Earlier attempts of periodic classification', NULL),
(2, 'Modern periodic table', 'High'),
(3, 'Periodic properties', 'High');
""")

mycursor.execute("""
INSERT INTO chemical_bonding_and_molecular_structure (sno, topics, weightage) VALUES
(1, 'Covalent and Co-ordinate Bonding', 'High'),
(2, 'Hybridisation and VSEPR Theory', 'High'),
(3, 'Back Bonding', NULL),
(4, 'Molecular Orbital Theory', 'High'),
(5, 'Characteristics of covalent compound', NULL),
(6, 'Ionic bond', NULL),
(7, 'Polarization', NULL),
(8, 'Properties of ionic compounds', NULL),
(9, 'Dipole moment', 'High'),
(10, 'Van Der Waals Forces, Hydrogen Bonding and Metallic Bonding', 'High');
""")

mycursor.execute("""
INSERT INTO states_of_matter (sno, topics, weightage) VALUES
(1, 'Gas laws and Ideal Gas Equation', 'High'),
(2, 'Mixture of gases', NULL),
(3, 'Kinetic theory of gases', NULL),
(4, "Real Gases and Van der Waal's Equation", NULL),
(5, 'Critical phenomena and liquefaction', NULL),
(6, 'Liquid State', NULL);
""")

mycursor.execute("""
INSERT INTO thermodynamics_c (sno, topics, weightage) VALUES
(1, 'System and surrounding', NULL),
(2, 'First Law and Basic Fundamentals of Thermodynamics', 'High'),
(3, 'Entropy and Second law of thermodynamics', 'High'),
(4, 'Third law of thermodynamics', 'High'),
(5, 'Carnot engine', NULL),
(6, 'Laws of Thermochemistry and Enthalpy Change', 'High');
""")

mycursor.execute("""
INSERT INTO chemical_equilibrium (sno, topics, weightage) VALUES
(1, "Le chatelier's principle", NULL),
(2, 'Law of Mass Action, Equilibrium Constant (Kc and Kp) and its Application', 'High');
""")

mycursor.execute("""
INSERT INTO ionic_equilibrium (sno, topics, weightage) VALUES
(1, 'Theories of Acids and Bases', 'High'),
(2, 'Ionic Product of Water', NULL),
(3, 'PH of solutions', 'High'),
(4, 'Salt Hydrolysis', NULL),
(5, 'Buffer solutions', NULL),
(6, 'Solubility', 'High'),
(7, 'Indicators', NULL);
""")

mycursor.execute("""
INSERT INTO redox_reactions (sno, topics, weightage) VALUES
(1, 'Oxidation number', NULL),
(2, 'Oxidation and Reduction Reactions', NULL),
(3, 'Types of redox reactions', 'High'),
(4, 'Balancing of redox reactions', NULL),
(5, 'Equivalence concept', 'High'),
(6, 'Redox titration', 'High');
""")

mycursor.execute("""
INSERT INTO hydrogen (sno, topics, weightage) VALUES
(1, 'Preparation and Properties of Hydrogen', 'High'),
(2, 'Chemical properties of hydrogen', NULL),
(3, 'Hydrides', NULL),
(4, 'Preparation and Properties of Hydrogen Peroxide', NULL),
(5, 'Chemical properties of hydrogen peroxide', 'High'),
(6, 'Preparation and Properties of Water', 'High'),
(7, 'Chemical properties of heavy water', NULL);
""")

mycursor.execute("""
INSERT INTO s_block_elements (sno, topics, weightage) VALUES
(1, 'Properties of S-block elements', 'High'),
(2, 'General Characteristics of Alkali Metals', 'High'),
(3, 'Compounds of Alkali Metals', NULL),
(4, 'Alkaline Earth Metals', 'High'),
(5, 'Compounds of Alkaline Earth Metals', 'High');
""")

mycursor.execute("""
INSERT INTO p_block_elements_group_13_14 (sno, topics, weightage) VALUES
(1, 'Boron and Its Compounds', 'High'),
(2, 'Aluminium and Its Compounds', NULL),
(3, 'Carbon and Its Compounds', 'High'),
(4, 'Silicon and Its Compounds', 'High'),
(5, 'Tin and Lead Containing Compounds', NULL);
""")

mycursor.execute("""
INSERT INTO general_organic_chemistry (sno, topics, weightage) VALUES
(1, 'IUPAC Nomenclature', 'High'),
(2, 'Classification of organic compounds', 'High'),
(3, 'Bond Cleavage', NULL),
(4, 'Reaction Intermediates', NULL),
(5, 'Electron displacement effects', 'High'),
(6, 'Conjugation and Aromaticity', 'High'),
(7, 'Attacking reagents', NULL),
(8, 'Isomerism of Organic Compounds', 'High'),
(9, 'Purification of Organic Compounds', 'High'),
(10, 'Qualitative analysis of organic compounds', 'High'),
(11, 'Quantitative analysis of organic compounds', 'High');
""")

mycursor.execute("""
INSERT INTO hydrocarbons (sno, topics, weightage) VALUES
(1, 'Properties and Preparation of Alkanes', NULL),
(2, 'Reactions of alkanes', 'High'),
(3, 'Properties and Preparation of Alkenes', 'High'),
(4, 'Reactions of alkenes', 'High'),
(5, 'Properties and Preparation of Alkynes', NULL),
(6, 'Reactions of alkynes', 'High'),
(7, 'Preparation and Reactions of cycloalkanes and cycloalkenes', NULL),
(8, 'Preparation and Reactions of Conjugate Dienes', NULL),
(9, 'Preparation and Properties of Benzene', NULL),
(10, 'Reactions of Benzene', NULL),
(11, 'Reactions of aromatic compounds', 'High');
""")

mycursor.execute("""
INSERT INTO environmental_chemistry (sno, topics, weightage) VALUES
(1, 'Environmental Pollution and pollutants', NULL),
(2, 'Air Pollution', 'High'),
(3, 'Water Pollution', 'High'),
(4, 'Land Pollution', NULL),
(5, 'Control of environmental pollution', NULL);
""")

mycursor.execute("""
INSERT INTO solid_state (sno, topics, weightage) VALUES
(1, 'Properties and Types of Solids', NULL),
(2, 'Crystal Structure of Solids', NULL),
(3, 'Cubic system', 'High'),
(4, 'Ionic structure', NULL),
(5, 'Stoichiometric defects', NULL),
(6, 'Non-stoichiometric defects', NULL),
(7, 'Electrical and Magnetic properties', NULL);
""")

mycursor.execute("""
INSERT INTO solutions (sno, topics, weightage) VALUES
(1, 'Solubility and Concentration of Solutions', 'High'),
(2, "Vapour pressure and raoult's law", 'High'),
(3, "Henry's law", NULL),
(4, 'Colligative Properties and Abnormal Molecular Masses', 'High');
""")

mycursor.execute("""
INSERT INTO electrochemistry (sno, topics, weightage) VALUES
(1, 'Cells and Electrode Potential, Nernst Equation', 'High'),
(2, 'Types of half cells', NULL),
(3, 'Concentration cell', NULL),
(4, 'Commercial Cells and Batteries', NULL),
(5, 'Corrosion', NULL),
(6, 'Conductance and Conductivity', 'High');
""")

mycursor.execute("""
INSERT INTO chemical_kinetics (sno, topics, weightage) VALUES
(1, 'Rate of reaction', 'High'),
(2, 'Rate law and rate constant', 'High'),
(3, 'Integrated rate laws', 'High'),
(4, 'Methods to determine order of reaction', 'High'),
(5, 'Parallel and Sequencial rate laws', NULL),
(6, 'Arrhenius theory', 'High'),
(7, 'Radioactivity', NULL);
""")

mycursor.execute("""
INSERT INTO surface_chemistry (sno, topics, weightage) VALUES
(1, 'Adsorption', 'High'),
(2, 'Adsorption isotherms', 'High'),
(3, 'Catalysis and Theories of Catalysis', NULL),
(4, 'Colloids', 'High'),
(5, 'Preparation and Purification of colloids', NULL),
(6, 'Properties of colloidal solution', 'High'),
(7, 'Emulsions and Gels', NULL),
(8, 'Nanostructures', NULL);
""")

mycursor.execute("""
INSERT INTO general_principles_and_processes_of_isolation_of_metals (sno, topics, weightage) VALUES
(1, 'Minerals and ores', 'High'),
(2, 'Concentration of the Ore', 'High'),
(3, 'Reduction to Crude Metal', 'High'),
(4, 'Refining of Crude Metal', 'High'),
(5, 'Flux and Refractory materials', NULL),
(6, 'Extraction of Metals', 'High');
""")

mycursor.execute("""
INSERT INTO p_block_elements_group_15_16_17_18 (sno, topics, weightage) VALUES
(1, 'Nitrogen and Its Compounds', 'High'),
(2, 'Phosphorus and Its Compounds', 'High'),
(3, 'Oxygen and Its Compounds', NULL),
(4, 'Sulphur and Its Compounds', 'High'),
(5, 'Halogens and Its Compounds', 'High'),
(6, 'Noble Gases', NULL);
""")

mycursor.execute("""
INSERT INTO d_and_f_block_elements (sno, topics, weightage) VALUES
(1, 'Properties of D-block elements', 'High'),
(2, 'Compounds of Transition Metals', 'High'),
(3, 'F-Block elements', 'High');
""")

mycursor.execute("""
INSERT INTO coordination_compounds (sno, topics, weightage) VALUES
(1, 'Terminology of coordination compounds', 'High'),
(2, 'Nomenclature of coordination compounds', NULL),
(3, 'Isomerism of coordination compounds', 'High'),
(4, 'Werner\'s theory and Valence Bond Theory', 'High'),
(5, 'Crystal Field Theory', 'High'),
(6, 'Stability of complex ion', NULL),
(7, 'Carbonyl Compounds', NULL);
""")

mycursor.execute("""
INSERT INTO haloalkanes_and_haloarenes (sno, topics, weightage) VALUES
(1, 'Preparation and Properties of Monohalides', 'High'),
(2, 'Preparation and Properties of Geminal and Vicinal Dihalides', NULL),
(3, 'Preparation and Properties of Aryl Halides', 'High'),
(4, 'Grignard Reagent', NULL);
""")

mycursor.execute("""
INSERT INTO alcohols_phenols_and_ethers (sno, topics, weightage) VALUES
(1, 'Preparation and Properties of Alcohols', 'High'),
(2, 'Reactions of Alcohols', 'High'),
(3, 'Preparation of Phenols', NULL),
(4, 'Properties of Phenol', NULL),
(5, 'Reactions of Phenol', 'High'),
(6, 'Preparation of Ethers', NULL),
(7, 'Reactions of Ethers', 'High'),
(8, 'Preparation of Oxiranes', NULL),
(9, 'Reactions of Oxiranes', NULL),
(10, 'Dihydric alcohols', NULL),
(11, 'Preparation and Reactions of Glycol', NULL),
(12, 'Reactions of Carbonyl Compounds', NULL);
""")
mydb.commit()

mycursor.execute("""
INSERT INTO aldehydes_and_ketones (sno, topics, weightage) VALUES
(1, 'Method of preparation for both aldehydes and ketones', 'High'),
(2, 'Method of preparation for Aldehydes', 'High'),
(3, 'Method of preparation for Ketones', NULL),
(4, 'Chemical reactions for aldehydes and ketones', 'High'),
(5, 'Reactions for aldehydes', NULL),
(6, 'Reactions for ketones', NULL),
(7, 'Tests for aldehyde and ketones', 'High');
""")

mycursor.execute("""
INSERT INTO carboxylic_acid_derivatives (sno, topics, weightage) VALUES
(1, 'Preparation and Properties of Carboxylic Acids', 'High'),
(2, 'Reaction Involving Cleavage of –OH Group', NULL),
(3, 'Reactions Involving Acid Group', NULL),
(4, 'Abnormal Behaviour of Formic Acid', NULL),
(5, 'Preparation and Properties of Acid Derivatives', 'High'),
(6, 'Preparation and Properties of Esters', NULL);
""")

mycursor.execute("""
INSERT INTO amines (sno, topics, weightage) VALUES
(1, 'Preparation and Properties of Amines', 'High'),
(2, 'Separation of mixture of amines', NULL),
(3, 'Nitrenes', NULL),
(4, 'Preparation and Properties of Amides', 'High'),
(5, 'Preparation and Properties of Cyanides', 'High'),
(6, 'Preparation and Properties of Isocyanides', NULL);
""")

mycursor.execute("""
INSERT INTO biomolecules (sno, topics, weightage) VALUES
(1, 'Carbohydrates', 'High'),
(2, 'Preparation and Reactions of Glucose', 'High'),
(3, 'Disaccharides and Polysaccharides', 'High'),
(4, 'Properties and Preparation of Amino Acids', 'High'),
(5, 'Proteins', 'High'),
(6, 'Nucleic Acids', 'High'),
(7, 'Vitamins', 'High'),
(8, 'Fats', NULL);
""")

mycursor.execute("""
INSERT INTO polymers (sno, topics, weightage) VALUES
(1, 'Classification of Polymers', 'High'),
(2, 'Preparation and Properties of Polymers', 'High');
""")

mycursor.execute("""
INSERT INTO chemistry_in_everyday_life (sno, topics, weightage) VALUES
(1, "Drugs and It's Classification", 'High'),
(2, 'Cleansing Agents', NULL),
(3, 'Enzymes and Receptors', 'High'),
(4, 'Artificial Sweetning Agents and Food Preservatives', NULL);
""")

mycursor.execute("""
INSERT INTO practical_chemistry (sno, topics, weightage) VALUES
(1, 'Radicals', NULL),
(2, 'Preliminary Tests', 'High'),
(3, 'Identification of Acid Radicals', NULL),
(4, 'Identification of Basic Radicals', 'High');
""")
mydb.commit()
mycursor.execute("""
INSERT INTO mathematics_in_physics (sno, topics, weightage) VALUES
(1, 'Fundamentals of Vectors', NULL),
(2, 'Addition and Subtraction of Vectors', 'High'),
(3, 'Multiplication of Vectors', 'High'),
(4, "Lami's Theorem", NULL),
(5, 'Errors of Measurement', 'High');
""")

mycursor.execute("""
INSERT INTO units_and_dimensions (sno, topics, weightage) VALUES
(1, 'Units', NULL),
(2, 'Dimensions', 'High');
""")

mycursor.execute("""
INSERT INTO motion_in_one_dimension (sno, topics, weightage) VALUES
(1, 'Rest and Motion', 'High'),
(2, 'Uniform Motion', 'High'),
(3, 'Graphs of motion in one dimension', 'High'),
(4, 'Non-uniform Motion', 'High'),
(5, 'Relative Motion', NULL),
(6, 'Motion Under Gravity', 'High');
""")

mycursor.execute("""
INSERT INTO motion_in_two_dimensions (sno, topics, weightage) VALUES
(1, 'Relative motion', 'High'),
(2, 'Projectile motion', 'High'),
(3, 'Uniform Circular Motion', 'High');
""")

mycursor.execute("""
INSERT INTO laws_of_motion (sno, topics, weightage) VALUES
(1, "Newton's laws of motion", 'High'),
(2, 'Equilibrium of Forces', 'High'),
(3, 'Spring force', 'High'),
(4, 'Frictional force', 'High'),
(5, 'Non-uniform Circular Motion', 'High');
""")

mycursor.execute("""
INSERT INTO work_power_energy (sno, topics, weightage) VALUES
(1, 'Work done', 'High'),
(2, 'Energy', 'High'),
(3, 'Power', 'High'),
(4, 'Circular motion', NULL);
""")

mycursor.execute("""
INSERT INTO center_of_mass_momentum_and_collision (sno, topics, weightage) VALUES
(1, 'momentum', 'High'),
(2, 'Centre of mass of discrete particles', NULL),
(3, 'Centre of mass of continuous mass distribution', 'High'),
(4, 'Motion of centre of mass', NULL),
(5, 'Impulse', NULL),
(6, 'Collisions', 'High'),
(7, 'Variable mass system', NULL);
""")

mycursor.execute("""
INSERT INTO rotational_motion (sno, topics, weightage) VALUES
(1, 'Moment of inertia of rigid bodies', 'High'),
(2, 'Torque', 'High'),
(3, 'Rotational kinematics', 'High'),
(4, 'Angular momentum and Angular impulse', 'High'),
(5, 'Rolling without Slipping', 'High'),
(6, 'Combination of translation and rotation', NULL),
(7, 'Collisions in rotation', NULL);
""")

mycursor.execute("""
INSERT INTO gravitation (sno, topics, weightage) VALUES
(1, "Newton's Law of Gravitation", 'High'),
(2, 'Gravitational field', NULL),
(3, 'Acceleration Due to Gravity', 'High'),
(4, 'Gravitational potential and Potential Energy', 'High'),
(5, 'Motion of satellite', 'High'),
(6, 'Kepler laws', NULL);
""")

mycursor.execute("""
INSERT INTO mechanical_properties_of_solids (sno, topics, weightage) VALUES
(1, 'Elasticity', NULL),
(2, "Young's Modulus and Breaking Stress", 'High'),
(3, 'Bulk Modulus', 'High'),
(4, 'Shearing stress', NULL),
(5, 'Work Done in Stretching a Wire', NULL);
""")

mycursor.execute("""
INSERT INTO mechanical_properties_of_fluids (sno, topics, weightage) VALUES
(1, 'Density', NULL),
(2, 'Pressure and thrust', 'High'),
(3, "Pascal's Law", NULL),
(4, "Archmidies Principle", NULL),
(5, 'Hydrodynamics', 'High'),
(6, 'Efflux of liquid', NULL),
(7, 'Surface tension', 'High'),
(8, 'Viscosity', 'High');
""")

mycursor.execute("""
INSERT INTO thermal_properties_of_matter (sno, topics, weightage) VALUES
(1, 'Thermometry', NULL),
(2, 'Thermal Expansion', 'High'),
(3, 'Calorimetry', 'High'),
(4, 'Conduction', 'High'),
(5, 'Convection', NULL),
(6, 'Radiation', 'High');
""")

mycursor.execute("""
INSERT INTO thermodynamics (sno, topics, weightage) VALUES
(1, 'Thermodynamic Systems', NULL),
(2, 'First Law of Thermodynamics', 'High'),
(3, 'Thermodynamic Processes', 'High'),
(4, 'Heat Engine, Refrigerator and Second Law of Thermodynamics', 'High');
""")

mycursor.execute("""
INSERT INTO kinetic_theory_of_gases (sno, topics, weightage) VALUES
(1, 'Gas Laws', NULL),
(2, 'Speed of Gas', 'High'),
(3, 'Degree of Freedom and Specific Heat', 'High'),
(4, 'Pressure and Energy of gas', 'High');
""")

mycursor.execute("""
INSERT INTO oscillations (sno, topics, weightage) VALUES
(1, 'Simple Harmonic Motion', 'High'),
(2, 'Energy of Simple Harmonic Motion', 'High'),
(3, 'Time Period and Frequency', 'High'),
(4, 'Applications of SHM', 'High'),
(5, "Superposition of S.H.M’s and Resonance", NULL),
(6, 'Angular oscillations', NULL);
""")

mycursor.execute("""
INSERT INTO waves_and_sound (sno, topics, weightage) VALUES
(1, 'Basics of Mechanical Waves', 'High'),
(2, 'Travelling Waves', 'High'),
(3, 'Interference and Superposition of Waves', NULL),
(4, 'Stationary waves', NULL),
(5, 'Vibration of String', 'High'),
(6, 'Organ Pipe (Vibration of Air Column)', 'High'),
(7, 'Beats', NULL),
(8, "Doppler's Effect", 'High'),
(9, 'Speed of Sound Waves', 'High'),
(10, 'Properties of Sound Waves', NULL);
""")

mycursor.execute("""
INSERT INTO electrostatics (sno, topics, weightage) VALUES
(1, 'Electric Charge and Coulomb's law', 'High'),
(2, 'Electric Field and Electric Field Lines', 'High'),
(3, 'Electric Potential and Potential Energy', 'High'),
(4, 'Electric Dipole', 'High'),
(5, 'Electric Flux and Gauss Law', 'High');
""")

mycursor.execute("""
INSERT INTO capacitance (sno, topics, weightage) VALUES
(1, 'Capacitance', 'High'),
(2, 'Grouping of capacitors', 'High'),
(3, 'Capacitors with Dielectric', 'High'),
(4, 'Force and Energy stored in capacitor', 'High'),
(5, 'Charging and Discarging of capacitors', NULL);
""")

mycursor.execute("""
INSERT INTO current_electricity (sno, topics, weightage) VALUES
(1, 'Electric Current and Drift of Electrons', 'High'),
(2, 'Resistance and Resistivity', 'High'),
(3, 'Color coding of resistors', NULL),
(4, 'Combination of Resistances', 'High'),
(5, 'Electric Cell or Battery', 'High'),
(6, "Kirchoffs Laws", 'High'),
(7, 'Electric Power and Heating Effect of Current', 'High'),
(8, 'Wheatstone Bridge', 'High'),
(9, 'Electric Instruments', 'High');
""")

mycursor.execute("""
INSERT INTO magnetic_properties_of_matter (sno, topics, weightage) VALUES
(1, 'Magnetism and Properties of Magnet', 'High'),
(2, 'Earths magnetic field', 'High'),
(3, 'Magnetic Equipments', NULL),
(4, 'Magnetic Materials and their Properties', 'High');
""")

mycursor.execute("""
INSERT INTO magnetic_effects_of_current (sno, topics, weightage) VALUES
(1, "Biot-Savart’s Law and Ampere’s Circuital Law", NULL),
(2, 'Magnetic Field', 'High'),
(3, 'Motion of Charged Particle in Magnetic Field', 'High'),
(4, 'Force and Torque on Current Carrying Conductor', 'High'),
(5, 'Magnetic Moment', 'High'),
(6, 'Magnetic Dipole', NULL);
""")
mydb.commit()
