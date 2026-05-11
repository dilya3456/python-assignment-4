class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print("Not implemented — use a child class")

    def print_results(self):
        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):
        return f"DataAnalyser: base class, {len(self.students)} students"


class TopStudentsAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)
        self.top_scorers_count = 0
        self.gpa_values_first5 = []
        self.good_assignments_count = 0
        self.top10 = []
        self.top5 = []
        self.valid_students = []

    def __str__(self):
        return f"TopStudentsAnalyser: Top Students, {len(self.students)} students"

    def get_top_students(self, students, n=10):
        return sorted(
            students,
            key=lambda x: float(x['final_exam_score']),
            reverse=True
        )[:n]

    def format_top_students(self, students):
        formatted = []
        for i in range(len(students)):
            student = students[i]
            formatted.append({
                'rank': i + 1,
                'student_id': student['student_id'],
                'country': student['country'],
                'major': student['major'],
                'final_exam_score': float(student['final_exam_score']),
                'GPA': float(student['GPA'])
            })
        return formatted

    def analyse(self):
        self.valid_students = []
        self.top_scorers_count = 0
        self.gpa_values_first5 = []
        self.good_assignments_count = 0
        self.top10 = []
        self.top5 = []

        for student in self.students:
            try:
                float(student['final_exam_score'])
                float(student['GPA'])
                # assignment_score may be missing in tests; default to 0
                float(student.get('assignment_score', '0'))
                self.valid_students.append(student)
            except ValueError:
                sid = student.get('student_id', 'UNKNOWN')
                print(f"Warning: could not convert value for student {sid} — skipping row.")
                continue

        self.top10 = self.get_top_students(self.valid_students)
        self.top5 = self.get_top_students(self.valid_students, 5)

        top_scorers = list(filter(
            lambda s: float(s['final_exam_score']) > 95,
            self.valid_students
        ))
        self.top_scorers_count = len(top_scorers)

        gpa_values = list(map(
            lambda s: float(s['GPA']),
            self.valid_students
        ))
        self.gpa_values_first5 = gpa_values[:5]

        good_assignments = list(filter(
            lambda s: float(s.get('assignment_score', '0')) > 90,
            self.valid_students
        ))
        self.good_assignments_count = len(good_assignments)

        self.result = {
            'analysis': 'Top 10 Students by Exam Score',
            'total_students': len(self.valid_students),
            'top_10': self.format_top_students(self.top10),
            'top_5': self.format_top_students(self.top5),
            'students_with_score_above_95': self.top_scorers_count,
            'gpa_values_first_5': self.gpa_values_first5,
            'students_with_assignment_above_90': self.good_assignments_count,
        }
        return self.result

    def print_results(self):
        print('=' * 30)
        print('TOP STUDENTS ANALYSIS REPORT')
        print('=' * 30)
        super().print_results()
        print('=' * 30)


class CountryAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def __str__(self):
        return f"CountryAnalyser: Country Analysis, {len(self.students)} students"

    def analyse(self):
        country_counts = {}
        for student in self.students:
            country = student.get('country', 'Unknown')
            if country in country_counts:
                country_counts[country] += 1
            else:
                country_counts[country] = 1

        top_3 = sorted(country_counts.items(), key=lambda x: x[1], reverse=True)[:3]
        self.result = {
            'analysis': 'Country Analysis',
            'total_students': len(self.students),
            'total_countries': len(country_counts),
            'top_3': top_3,
            'all_countries': country_counts,
        }
        return self.result

    def print_results(self):
        print('=' * 30)
        print('COUNTRY ANALYSIS REPORT')
        print('=' * 30)
        super().print_results()
        print('=' * 30)
