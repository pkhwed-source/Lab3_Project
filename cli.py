def add_array_commands(subparsers):
    # Команда заполнения массива
    fill_parser = subparsers.add_parser("fill")

    fill_parser.add_argument(
        "-c", "--count",
        type=int,
        required=True
    )

    fill_parser.add_argument(
        "--min",
        dest="low",
        type=int,
        default=-100
    )

    fill_parser.add_argument(
        "--max",
        dest="high",
        type=int,
        default=100
    )

    fill_parser.add_argument(
        "--seed",
        type=int
    )

    fill_parser.add_argument(
        "-o", "--output"
    )

    # Команда сортировки
    sort_parser = subparsers.add_parser("sort")

    sort_parser.add_argument(
        "-m", "--method",
        choices=["bubble", "selection", "insertion", "counting"],
        required=True
    )

    sort_parser.add_argument(
        "--order",
        choices=["asc", "desc"],
        default="asc"
    )

    sort_parser.add_argument(
        "-i", "--input"
    )

    sort_parser.add_argument(
        "-o", "--output"
    )

    # Команда поиска
    search_parser = subparsers.add_parser("search")

    search_parser.add_argument(
        "-v", "--value",
        type=int,
        required=True
    )

    search_parser.add_argument(
        "-i", "--input"
    )



