# Данные и веса

Файлы данных (около 1 ГБ) в репозиторий не входят: GitHub не принимает файлы больше 100 МиБ.
Разместите их на Google Drive в тех же папках, где они лежали при подготовке, либо задайте `LIDAR_DATA_ROOT`.
Ссылка на архив (Zenodo, Google Drive, Hugging Face, релиз GitHub): ______

Описание папок, ролей, размеров и дат:

```
Происхождение данных и весов (сами файлы в проект не копируются)
Дата отчёта: 29.11.2026 19:12

six_lidar_dataset
  роль: Набор шести лидаров: результат 3Dmodel (ячейка 30, удаление земли 0,08 м); вход для 3D_Model_neuro
  путь: /content/drive/MyDrive/Colab Notebooks/Puma/14.10.26/datasets/robust_os1_layout/refined_six_lidars/six_lidar_dataset
  файлов: 463, размер: 372 МБ, изменена: 30.10.2026 15:47

scene_000_20261031_091522_256605
  роль: Обучающая сцена и прогоны базового обучения (3D_Model_neuro; читает six_lidar_dataset)
  путь: /content/drive/MyDrive/Colab Notebooks/Puma/14.10.26/datasets/robust_os1_layout/refined_six_lidars/six_lidar_dataset/center_offset_pipeline/training_scenes/scene_000_20261031_091522_256605
  файлов: 409, размер: 276 МБ, изменена: 31.10.2026 09:15

all_blocks_layernorm_20261031_113636_674492
  роль: Базовое обучение, ячейка 24 (3D_Model_neuro)
  путь: /content/drive/MyDrive/Colab Notebooks/Puma/14.10.26/datasets/robust_os1_layout/refined_six_lidars/six_lidar_dataset/center_offset_pipeline/training_scenes/scene_000_20261031_091522_256605/all_blocks_layernorm_20261031_113636_674492
  файлов: 5, размер: 4 МБ, изменена: 31.10.2026 11:36

all_blocks_fixed_samples_20261031_114650_795316
  роль: BASE_RUN_DIR: обучение на фиксированных примерах, ячейка 27
  путь: /content/drive/MyDrive/Colab Notebooks/Puma/14.10.26/datasets/robust_os1_layout/refined_six_lidars/six_lidar_dataset/center_offset_pipeline/training_scenes/scene_000_20261031_091522_256605/all_blocks_fixed_samples_20261031_114650_795316
  файлов: 235, размер: 69 МБ, изменена: 31.10.2026 11:46

context4096_20261101_180935_801492
  роль: Базовая контрольная точка дообучения, ячейка 42; здесь же model_definition.py
  путь: /content/drive/MyDrive/Colab Notebooks/Puma/14.10.26/datasets/robust_os1_layout/refined_six_lidars/six_lidar_dataset/center_offset_pipeline/training_scenes/scene_000_20261031_091522_256605/context4096_20261101_180935_801492
  файлов: 128, размер: 144 МБ, изменена: 01.11.2026 18:09

20261107_103340
  роль: Синтетические сцены (3D_New_Sintetic, ячейка 11)
  путь: /content/drive/MyDrive/container_augmented_scenes/20261107_103340
  файлов: 35, размер: 112 МБ, изменена: 07.11.2026 10:33

20261107_105723
  роль: Дообучение FT_CONFIG и результаты (3D_New_Sintetic, диагностика); здесь же model_definition.py
  путь: /content/drive/MyDrive/container_finetuning/20261107_105723
  файлов: 614, размер: 459 МБ, изменена: 07.11.2026 10:57

vertical_split_20261107_134203
  роль: Разделение по ярусам для анализа операций (диагностика, ячейка 20)
  путь: /content/drive/MyDrive/container_finetuning/20261107_105723/vertical_split_20261107_134203
  файлов: 46, размер: 13 МБ, изменена: 07.11.2026 13:42

20261107_082242
  роль: Оценка на GOOSE (3D_Real)
  путь: /content/drive/MyDrive/GOOSE_model_evaluation/20261107_082242
  файлов: 26, размер: 118 МБ, изменена: 07.11.2026 08:22

container_augmented_scenes
  роль: Аугментированные сцены (3D_Image, диагностика)
  путь: /content/drive/MyDrive/container_augmented_scenes
  файлов: 35, размер: 112 МБ, изменена: 07.11.2026 10:33

```
