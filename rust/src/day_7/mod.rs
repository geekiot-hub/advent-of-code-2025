use std::{
    fs::File,
    io::{BufRead, BufReader},
};

fn answer_for_part_one(lines: &mut Vec<Vec<char>>) -> u32 {
    // Считаем кол-во раз, когда луч разделялся
    let mut split_count: u32 = 0;

    // Проходимся по всем индексам в lines
    for i in 0..lines.len() {
        // Игнорируем первую строчку
        if i == 0 {
            continue;
        }

        // Проходимся по всем индексам в строке
        for j in 0..lines[i].len() {
            // Получаем значение выщестоящего символа
            let higher_symbol = lines[i - 1][j];

            // Получаем ссылку на текущий символ
            let current_symbol = &mut lines[i][j];

            // Продолжаем луч в подходящей для него среде
            if *current_symbol == '.' {
                if higher_symbol == '|' {
                    *current_symbol = '|';
                }
            } else if *current_symbol == '^' {
                // Или раздваиваем его
                if higher_symbol == '|' {
                    split_count += 1;

                    let (left_idx, right_idx) = (j - 1, j + 1);
                    if left_idx > 0 {
                        lines[i][left_idx] = '|';
                    }
                    if right_idx < lines[i].len() {
                        lines[i][right_idx] = '|';
                    }
                }
            }
        }
    }
    split_count
}

fn answer_for_chapter_two(lines: &[Vec<char>]) -> u64 {
    // Получаем размерность для lines
    let (m, n) = (lines.len(), lines[0].len());

    // Создаем карту для подсчета нулей.
    let mut dp = vec![vec![0u64; n]; m];

    // Устанавливаем начальный путь для карты
    if let Some(start_col) = lines[0].iter().position(|&c| c == '|') {
        dp[0][start_col] = 1;
    }

    // Проходимся по всем остальным элементам сверху вниз
    for i in 1..m {
        for j in 0..n {
            // Если кол-во путей у верхнего элемента - 0, то пропускаем этот элемент
            if dp[i - 1][j] == 0 {
                continue;
            }

            // В ином случае обрабатываем этот элемент
            match lines[i][j] {
                // Если это просто подходящая среда, то добавляем к ней предыдущии пути
                '.' => {
                    dp[i][j] += dp[i - 1][j];
                }

                // Если это разделитель, то добавляем к сторонам по бокам от него
                // предыдущии им пути
                '^' => {
                    if j > 0 {
                        dp[i][j - 1] += dp[i - 1][j];
                    }
                    if j + 1 < n {
                        dp[i][j + 1] += dp[i - 1][j];
                    }
                }
                _ => {}
            }
        }
    }

    // Считаем итоговую сумму путей на нижнем уровне
    dp.last().unwrap().iter().sum()
}

pub fn main() {
    let file = File::open("./src/day_7/input.txt").unwrap();
    let reader = BufReader::new(file);

    // Получаем вектор, состоящий из векторов символов
    let mut lines: Vec<Vec<char>> = reader
        .lines()
        .map(|f| f.unwrap().chars().collect())
        .collect();

    // Заменяем 'S' на '|'
    for symbol in lines[0].iter_mut() {
        if *symbol == 'S' {
            *symbol = '|';
            break;
        }
    }

    println!("Answer First: {}", answer_for_part_one(&mut lines.clone()));
    println!(
        "Answer Second: {}",
        answer_for_chapter_two(&mut lines.clone())
    );
}
