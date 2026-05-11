import os
from analytics import FileManager, DataLoader, ResultSaver, Report
from analytics.analyser import TopStudentsAnalyser, CountryAnalyser


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_dir, 'students.csv')
    output_dir = os.path.join(base_dir, 'output')
    result_path = os.path.join(output_dir, 'result.json')

    fm = FileManager(csv_path)
    if not fm.check_file():
        print('Stopping program.')
        return

    fm.create_output_folder(output_dir)

    dl = DataLoader(csv_path)
    dl.load()
    dl.preview()

    analysers = [TopStudentsAnalyser(dl.students), CountryAnalyser(dl.students[:10])]
    print('-' * 30)
    print('Running all analysers:')
    print('-' * 30)
    for a in analysers:
        print(a)
        a.analyse()
        a.print_results()

    saver = ResultSaver(analysers[0].result, result_path)
    report = Report(analysers[0], saver)
    report.generate()


if __name__ == '__main__':
    main()
