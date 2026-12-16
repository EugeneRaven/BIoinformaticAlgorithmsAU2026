# Homework 1
ФИО: Мамина Мария Александровна
Группа: 402
## Выполненные задачи
- Reverse Complement
- Neighbors
- Frequent Words with Mismatches and Reverse Complements

## Git commands
- `git status` — посмотреть состояние файлов
- `git diff` — посмотреть изменения
- `git add FILE` — подготовить файл к коммиту
- `git commit -m "MESSAGE"` — создать коммит
- `git push` — отправить коммиты на GitHub
- `git log --oneline` — посмотреть историю
- `git branch NAME` — создать ветку
- `git switch NAME` — перейти в другую ветку
- `git switch -c NAME` — создать ветку и перейти в неё
- `git merge BRANCH` — выполнить слияние
- `git revert -m 1 HASH` — отменить merge-коммит
- `git revert HASH` — отменить обычный коммит
- `git log --oneline --graph --all` — показать историю и ветвление
- `git branch -d NAME` — удалить локальную ветку
- `git push origin --delete NAME` — удалить удалённую ветку

## Branching and revert
После первого слияния в ветке были файлы и из Testing, и из основной ветки. После отмены пропал файл, существовавший только в Testing.
1.-2. Ожидалось, что HW1 и testing останутся такими же, как и до слияния.
3. Потому что последующее задание было добавлено уже после отмены слияния. Видимо, сливаются только действия с этого момента.
4. Neighbors восстановился отменой коммита, отменившего изначальное слияние веток.
