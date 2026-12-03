def main():
    rows = []
    sold = {}
    kinds = {}

    try:
        with open('snacks.txt') as file:
            for line in file:
                fields = line.strip().split(',')
                if len(fields) != 3:
                    continue
                name, snack, amount = fields
                try:
                    amount = int(amount)
                except ValueError:
                    continue
                rows.append([name, snack, amount])
                sold[name] = amount
                if snack not in kinds:
                    kinds[snack] = []
                kinds[snack].append(name)
    except FileNotFoundError:
        print('File not found.')
        return

    print(len(rows))
    print('Sold:', sold)
    print('Kinds:', kinds)
    print(len(kinds.get('chips', [])))

    with open('big.txt', 'w') as file:
        for row in rows:
            if row[2] >= 3:
                file.write(row[0] + '\n')


if __name__ == '__main__':
    main()
