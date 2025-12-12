# Drone Mission Control System

Комплексна система керування місіями дронів з використанням патернів проектування.

## Зміст

- [Огляд](#огляд)
- [Типи місій](#типи-місій)
- [Архітектура](#архітектура)
- [Встановлення](#встановлення)
- [Як запустити](#як-запустити)
- [API](#api)
- [Тестування](#тестування)

## Огляд

Система для керування автономними місіями дронів у різних середовищах (повітря, море, поверхня) з використанням міцної архітектури на основі патернів проектування.

## Типи місій

### 1. SeaExploration (Дослідження моря)
- **Середовище**: Підводне
- **Платформа**: Sea (підводний дрон)
- **Операції**:
  - Сканування дна сонаром
  - Збір проб води
  - Підводна фотозйомка
  - Виявлення морського життя

### 2. Agriculture (Сільське господарство)
- **Середовище**: Повітря
- **Платформа**: Air (літаючий дрон)
- **Операції**:
  - Польоти сіткою над полем
  - Мультиспектральне сканування
  - Виявлення проблемних зон
  - Розпилення добрив/пестицидів

### 3. DefectsDetection (Виявлення дефектів)
- **Середовище**: Повітря
- **Платформа**: Air
- **Операції**:
  - Інспекція інфраструктури
  - Виявлення тріщин та дефектів
  - Термальний аналіз
  - 3D картування

### 4. CriminalSearch (Пошук злочинців)
- **Середовище**: Повітря
- **Платформа**: Air
- **Операції**:
  - Патрулювання зони пошуку
  - Термальне сканування
  - Розпізнавання облич
  - Відстеження цілей

### 5. MedicalDelivery (Доставка ліків)
- **Середовище**: Повітря
- **Платформа**: Air
- **Операції**:
  - Швидка екстрена доставка
  - Контроль температури вантажу
  - Точна посадка
  - Підтвердження доставки

## Архітектура

### Патерни проектування

1. **Template Method** - Стандартний робочий процес місії (10 кроків)
2. **Bridge** - Відокремлення логіки місії від платформ руху
3. **Strategy** - Динамічна реакція на середовище
4. **Observer** - Система подій середовища
5. **Factory** - Створення повних систем місій
6. **Chain of Responsibility** - Ланцюг безпеки (4 рівні)
7. **Abstract Factory** - Композиція місій

### Структура проекту
```
drone_patterns_lab/
├── drones/
│   ├── api/              # HTTP API (FastAPI)
│   ├── bridge/           # Платформи руху
│   ├── config/           # Конфігурації
│   ├── cor/              # Chain of Responsibility
│   ├── environment/      # Симуляції середовища
│   ├── factory/          # Фабрики місій
│   ├── missions/         # 5 типів місій
│   ├── observer/         # Система подій
│   ├── strategy/         # Стратегії реакції
│   ├── template/         # Template Method
│   └── utils/            # Утиліти
├── tests/                # Тести
├── docs/                 # Документація
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Встановлення

### Варіант 1: Через pip
```bash
pip install -r requirements.txt
```

### Варіант 2: Editable install
```bash
pip install -e .
```

### Залежності

- Python >= 3.9
- fastapi >= 0.104.0
- uvicorn >= 0.24.0
- pydantic >= 2.0.0
- pytest >= 7.4.0

## Як запустити

### 1. Простий приклад (для початку)
```bash
python example_config.py
```
Це запустить одну місію SeaExploration з детальним виводом.

# Конфігурація місії
config = {
    "mission_id": "TEST_001",
    "mission_type": "SeaExploration",
    "environment_type": "sea",
    "platform_type": "sea",
    "mode": "single",
    "target_area": {"x": 500.0, "y": 500.0, "z": -50.0},
    "base_area": {"x": 0.0, "y": 0.0, "z": 0.0}
}

# Приклади конфігурацій

# Конфігурація 1: SeaExploration
{
  "mission_id": "SEA_001",
  "mission_type": "SeaExploration",
  "environment_type": "sea",
  "platform_type": "sea",
  "mode": "single",
  "target_area": {"x": 500.0, "y": 500.0, "z": -50.0},
  "base_area": {"x": 0.0, "y": 0.0, "z": 0.0},
  "thresholds": {},
  "behavior_params": {}
}

# Конфігурація 2: Agriculture
{
  "mission_id": "AGR_001",
  "mission_type": "Agriculture",
  "environment_type": "air",
  "platform_type": "air",
  "mode": "single",
  "target_area": {"x": 1000.0, "y": 1000.0, "z": 30.0},
  "base_area": {"x": 0.0, "y": 0.0, "z": 0.0},
  "thresholds": {},
  "behavior_params": {}
}

# Конфігурація 3: DefectsDetection
{
  "mission_id": "DEF_001",
  "mission_type": "DefectsDetection",
  "environment_type": "air",
  "platform_type": "air",
  "mode": "single",
  "target_area": {"x": 200.0, "y": 50.0, "z": 25.0},
  "base_area": {"x": 0.0, "y": 0.0, "z": 0.0},
  "thresholds": {},
  "behavior_params": {}
}

# Конфігурація 4: CriminalSearch
{
  "mission_id": "CRIM_001",
  "mission_type": "CriminalSearch",
  "environment_type": "air",
  "platform_type": "air",
  "mode": "swarm",
  "target_area": {"x": 2000.0, "y": 2000.0, "z": 100.0},
  "base_area": {"x": 0.0, "y": 0.0, "z": 0.0},
  "thresholds": {},
  "behavior_params": {}
}

# Конфігурація 5: MedicalDelivery
{
  "mission_id": "MED_001",
  "mission_type": "MedicalDelivery",
  "environment_type": "air",
  "platform_type": "air",
  "mode": "single",
  "target_area": {"x": 5000.0, "y": 3000.0, "z": 0.0},
  "base_area": {"x": 0.0, "y": 0.0, "z": 0.0},
  "thresholds": {},
  "behavior_params": {}
}

# Запустіть сервер
python -m drones.api.server
