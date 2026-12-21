"""Definición de las 16 rutas: (nombre, para qué, partes, proyecto final)."""
B = [1, 2, 3]

RUTAS = [
    ("Clínica", "Comprender evaluación, psicopatología e intervención con criterio de evidencia.", B + [20, 22, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 56], "Formulación de un caso ficticio con hipótesis alternativas, plan basado en evidencia y criterios de derivación."),
    ("Neuropsicología", "Relacionar cerebro y conducta y entender la evaluación neuropsicológica.", B + [4, 5, 6, 7, 9, 13, 14, 20, 23, 28, 40], "Informe ficticio de perfil cognitivo con sus límites de interpretación."),
    ("Cognitiva y experimental", "Estudiar procesos mentales con diseños experimentales.", B + [6, 7, 8, 9, 10, 11, 50, 57, 59], "Protocolo prerregistrable de un experimento con plan de análisis."),
    ("Desarrollo", "Seguir el cambio psicológico desde lo prenatal hasta la vejez.", B + [13, 14, 15, 16, 17, 25, 53], "Línea de desarrollo de un caso ficticio con factores de riesgo y protección."),
    ("Educacional", "Aplicar la psicología al aprendizaje, la inclusión y la convivencia.", B + [7, 8, 9, 11, 12, 13, 14, 34, 58], "Plan de apoyo para un aula ficticia, con medidas de seguimiento."),
    ("Organizacional y RR. HH.", "Trabajar selección, desempeño, liderazgo y salud laboral con rigor.", B + [12, 17, 18, 19, 20, 35, 36, 56], "Diagnóstico de una organización ficticia con instrumento, plan y resguardos éticos."),
    ("Social", "Entender actitudes, influencia, grupos y conflicto.", B + [18, 19, 53, 54, 55, 57], "Análisis de un fenómeno colectivo con explicaciones rivales."),
    ("Forense y jurídica", "Conocer el aporte psicológico a la justicia y sus límites.", B + [9, 20, 22, 24, 28, 37, 38, 56], "Borrador de peritaje ficticio que separe hechos, inferencias e incertidumbre."),
    ("Salud", "Relacionar conducta, enfermedad, dolor y adherencia.", B + [4, 12, 22, 27, 29, 30, 39, 51], "Programa ficticio de cambio de conducta con indicadores."),
    ("Deporte", "Aplicar la psicología al rendimiento y la recuperación.", B + [7, 12, 19, 39, 41, 51], "Plan psicológico de temporada para un equipo ficticio."),
    ("Comunitaria", "Intervenir con participación, prevención y redes.", B + [18, 19, 42, 43, 53, 55, 56], "Diagnóstico participativo simulado y plan de prevención."),
    ("Investigación y psicometría", "Diseñar, medir y sintetizar evidencia.", B + [20, 21, 23, 57, 59, 60], "Estudio de validación simulado con código y datos sintéticos reproducibles."),
    ("UX y consumidor", "Diseñar para personas sin manipularlas.", B + [6, 7, 10, 18, 44, 45, 46, 47], "Auditoría de un producto ficticio con pruebas de uso y revisión de patrones engañosos."),
    ("Crisis y emergencias", "Apoyar en desastres, duelo y situaciones críticas sin causar daño.", B + [12, 24, 26, 42, 43, 56], "Protocolo ficticio de primeros auxilios psicológicos y derivación."),
    ("Gerontología", "Comprender envejecimiento, cognición y bienestar en la vejez.", B + [9, 14, 15, 28, 39, 40, 51], "Plan de acompañamiento para una persona mayor ficticia y su entorno."),
    ("Psicología computacional e IA", "Modelar la mente y evaluar la relación humano-IA.", B + [10, 46, 47, 48, 49, 50, 59], "Evaluación de riesgos de un asistente conversacional ficticio."),
]

# Módulos que se suman a cada ruta, por nombre.
EXTRA = {
    "Clínica": ["Conducta suicida y prevención", "Adicciones", "Psicoterapia de grupo", "Psicodiagnóstico y formulación", "Práctica profesional y supervisión", "Trastornos mentales graves y recuperación", "Consejería y acompañamiento psicológico", "Habilidades profesionales e interpersonales", "Psicopatología infantil y adolescente", "Evaluación infantojuvenil", "Psicoterapia con niñas, niños y adolescentes"],
    "Neuropsicología": ["Rehabilitación neuropsicológica", "Psicofarmacología para psicólogos", "Psicofisiología", "Neurociencia cognitiva y afectiva", "Psicología evolucionista y comparada", "Sueño, ritmos y conciencia", "Ética profesional"],
    "Cognitiva y experimental": ["Juicio y toma de decisiones", "Psicolingüística", "Análisis de datos con R y Python", "Análisis de la conducta", "Psicología del arte, la estética y la música", "Neurociencia cognitiva y afectiva", "Filosofía de la mente y epistemología", "Sistemas teóricos contemporáneos", "Historia de la psicología", "Psicología evolucionista y comparada", "Sueño, ritmos y conciencia", "Ética profesional"],
    "Desarrollo": ["Psicología de la adolescencia", "Psicogerontología", "Psicopatología infantil y adolescente", "Psicología perinatal y reproductiva", "Evaluación infantojuvenil", "Psicoterapia con niñas, niños y adolescentes", "Ética profesional"],
    "Educacional": ["Orientación vocacional y de carrera", "Psicología de la educación superior", "Neurodiversidad y discapacidad", "Psicología escolar", "Enseñanza y divulgación de la psicología", "Análisis de la conducta", "Ética profesional"],
    "Organizacional y RR. HH.": ["Salud ocupacional y ergonomía", "Desarrollo organizacional y consultoría", "Psicología militar, policial y de seguridad"],
    "Social": ["Psicología de género", "Psicología política y de la paz", "Psicología de la familia", "Bases socioculturales de la psicología", "Intervención y facilitación de grupos", "Psicología de la religión y la espiritualidad", "Sexualidad y relaciones", "Psicología ambiental y del tránsito", "Historia de la psicología", "Ética profesional"],
    "Forense y jurídica": ["Psicología criminológica", "Protección de la niñez y justicia"],
    "Salud": ["Psicooncología y cuidados paliativos", "Psicología hospitalaria e interconsulta", "Psicología pediátrica", "Psicología perinatal y reproductiva", "Sueño, ritmos y conciencia", "Sexualidad y relaciones", "Ética profesional"],
    "Comunitaria": ["Salud mental y políticas públicas", "Pueblos indígenas e interculturalidad en salud", "Trastornos mentales graves y recuperación", "Bases socioculturales de la psicología", "Intervención y facilitación de grupos", "Psicología en América Latina y Chile", "Intervención y evaluación de programas como investigación", "Psicología ambiental y del tránsito"],
    "Investigación y psicometría": ["Investigación cualitativa", "Lectura y escritura científica", "Análisis de datos con R y Python", "Intervención y evaluación de programas como investigación", "Proyecto integrador final", "Ética profesional"],
    "Crisis y emergencias": ["Conducta suicida y prevención"],
    "UX y consumidor": ["Psicología de los medios y la comunicación", "Ética profesional"],
    "Psicología computacional e IA": ["Ética profesional"],
    "Gerontología": ["Psicogerontología", "Ética profesional"],
    "Deporte": ["Ética profesional"],
}
