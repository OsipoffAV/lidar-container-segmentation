# Сегментация контейнеров в облаках точек LiDAR: код для проверки результатов диплома

Код проверки результатов диплома: подготовка данных шести лидаров, обучение модели предсказания центров контейнеров, дообучение на синтетических сценах, оценка на реальных данных GOOSE, диагностика предсказаний и построение рисунков.

## Структура
- `notebooks/` — ноутбуки Colab (только итоговые ветки; номер ячейки исходного ноутбука указан в комментарии).
- `src/` — справочное определение модели.
- `docs/` — отчёт о выборе ячеек и происхождение данных.
- `DATA.md` — где взять данные и веса.

## Запуск
1. Скачайте данные по DATA.md и разместите на Google Drive.
2. Откройте ноутбук кнопкой Open In Colab, включите GPU (Среда выполнения — Сменить тип среды выполнения).
3. Для `3D_Model_neuro` сначала выполните `00_setup_ptv3_environment` (клон PTv3 на коммит `4e277e6802`; живёт до перезапуска сессии).
4. В каждом ноутбуке выполните первую ячейку (зависимости и монтирование Диска), затем остальные.
5. Порядок: `00_setup_ptv3_environment` → `3Dmodel` → `3D_Model_neuro` → `3D_New_Sintetic` → `3D_Real` → `Container_saved_predictions_diagnostics` → `Risunok_5_sravnenie_DBSCAN_Colab` → `3D_Image` → `Figure_3_1_synthetic_scenes`.
6. Каждый запуск создаёт новую папку с отметкой времени; исходные прогоны не перезаписываются. Ячейка 30 `3Dmodel` остановится, если папка `six_lidar_dataset` уже заполнена: чтобы пересчитать набор, задайте другой `SCAN["output_subdir"]`.
7. На GPU T4 PTv3 работает через медленный путь (предупреждения Triton/SDPA в выводе безвредны).

## Параметры и ячейки

| Параметр | Где задан (ноутбук:ячейка) |
|---|---|
| Точек в блоке | 3D_Model_neuro:41, 3D_Model_neuro:42, 3D_New_Sintetic:13, 3D_Real:1, 3D_Real:5 |
| Удаление земли, м | 3Dmodel:30 |
| Воксель, м | 3Dmodel:30, 3D_Model_neuro:18, 3D_Model_neuro:24, 3D_Model_neuro:41, 3D_Model_neuro:42, 3D_New_Sintetic:13 ... |
| MeanShift bandwidth, м | 3D_New_Sintetic:13, 3D_Real:1 |
| Порог центра, м | 3D_Model_neuro:39, 3D_New_Sintetic:5, 3D_Real:7, 3D_Real:32, Container_saved_predictions_diagnostics:6, Risunok_5_sravnenie_DBSCAN_Colab:2 ... |
| Допуск поверхности, м | 3D_New_Sintetic:7, Container_saved_predictions_diagnostics:6, Container_saved_predictions_diagnostics:20, Risunok_5_sravnenie_DBSCAN_Colab:2 |
| Доля 0,90 | 3D_Model_neuro:7, 3D_Model_neuro:24, 3D_Model_neuro:27, 3D_New_Sintetic:5, Risunok_5_sravnenie_DBSCAN_Colab:2, 3D_Image:0 ... |
| IoU 0,50 | 3D_Model_neuro:39, 3D_Model_neuro:42, 3D_New_Sintetic:13, 3D_Real:1, 3D_Real:25, Container_saved_predictions_diagnostics:3 ... |
| Оптимизатор AdamW | 3D_Model_neuro:18, 3D_Model_neuro:24, 3D_Model_neuro:27, 3D_Model_neuro:42, 3D_New_Sintetic:29 |
| Начальное число 20261107 | 3D_New_Sintetic:2, 3D_New_Sintetic:21, 3D_Real:13, Container_saved_predictions_diagnostics:3, Container_saved_predictions_diagnostics:24, Risunok_5_sravnenie_DBSCAN_Colab:12 ... |

Дата сборки: 29.11.2026.
