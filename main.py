"""Browser QA assertions over page snapshots."""


def run_checks(page_text, expected):
    results = [{'text': item, 'found': item.lower() in page_text.lower()} for item in expected]
    return {'passed': all(r['found'] for r in results), 'results': results}


def main():
    print(run_checks('Welcome to our Pricing page', ['welcome', 'pricing']))


if __name__ == '__main__':
    main()
