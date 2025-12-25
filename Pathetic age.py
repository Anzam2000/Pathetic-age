import telebot

# Инициализация бота (замени 'TOKEN' на свой токен)
bot = telebot.TeleBot('')


class Player:
    def __init__(self, gender, clas, biography):
        self.gender = gender
        self.clas = clas
        self.biography = biography

    def get_info(self):
        return f"Пол: {self.gender}\nКласс: {self.clas}\nБиография: {self.biography}"


class Helper:
    def hello(self, message):
        bot.send_message(message.chat.id, "Приветствуем вас в прототипе игры Pathetic age")

    def help(self, message):
        bot.send_message(message.chat.id,
                         "В начале игры вам надо настроить персонажа, в вводе характеристик (начинаются с принуждения) нужно вводить числовые значения, до этого текстовое")

        bot.send_message(message.chat.id,
                         "Используйте команды:\n/start - начать\n/create_character - создать персонажа\n/show_player - показать персонажа\n/inventory - управление инвентарем\n/help - помощь")
    def start_play(self, message):
        bot.send_message(message.chat.id,
                         "Теперь приступим к началу игры!")



class People(Player):
    def __init__(self, gender, clas, biography):
        super().__init__(gender, clas, biography)
        self.health = 120
        self.max_health = 120


class Elf(Player):
    def __init__(self, gender, clas, biography):
        super().__init__(gender, clas, biography)
        self.health = 90
        self.max_health = 90


class Gnom(Player):
    def __init__(self, gender, clas, biography):
        super().__init__(gender, clas, biography)
        self.health = 110
        self.max_health = 110


class Kind:
    def __init__(self, eyes, hair, skin, ears, nose, mouth):
        self.eyes = eyes
        self.hair = hair
        self.skin = skin
        self.ears = ears
        self.nose = nose
        self.mouth = mouth

    def get_info(self):
        return f"Внешность:\nГлаза: {self.eyes}\nВолосы: {self.hair}\nКожа: {self.skin}\nУши: {self.ears}\nНос: {self.nose}\nРот: {self.mouth}"


class Passive:
    def __init__(self, coercion, stealing, trap_making, survival, herbalism, poison_making, combat_training,
                 combat_tactics):
        self.coercion = coercion
        self.stealing = stealing
        self.trap_making = trap_making
        self.survival = survival
        self.herbalism = herbalism
        self.poison_making = poison_making
        self.combat_training = combat_training
        self.combat_tactics = combat_tactics

    def get_info(self):
        return f"Пассивные навыки:\nПринуждение: {self.coercion}\nКража: {self.stealing}\nСоздание ловушек: {self.trap_making}\nВыживание: {self.survival}\nГербализм: {self.herbalism}\nСоздание ядов: {self.poison_making}\nБоевая подготовка: {self.combat_training}\nБоевая тактика: {self.combat_tactics}"


class Atributes:
    def __init__(self, rogue, warrior, dual_weapon, archery, weapon_and_shield, two_handed):
        self.rogue = rogue
        self.warrior = warrior
        self.dual_weapon = dual_weapon
        self.archery = archery
        self.weapon_and_shield = weapon_and_shield
        self.two_handed = two_handed

    def get_info(self):
        return f"Атрибуты:\nРазбойник: {self.rogue}\nВоин: {self.warrior}\nДвойное оружие: {self.dual_weapon}\nСтрельба из лука: {self.archery}\nОружие и щит: {self.weapon_and_shield}\nДвуручное оружие: {self.two_handed}"


class Spells:
    def __init__(self, Arcane, Primal, Creation, Spirit, Entropy, Specializations):
        self.Arcane = Arcane
        self.Primal = Primal
        self.Creation = Creation
        self.Spirit = Spirit
        self.Entropy = Entropy
        self.Specializations = Specializations

    def get_info(self):
        spec_info = ', '.join(self.Specializations) if self.Specializations else "Нет"
        return f"Заклинания:\nМагия: {self.Arcane}\nПриродная магия: {self.Primal}\nМагия творения: {self.Creation}\nМагия духа: {self.Spirit}\nМагия энтропии: {self.Entropy}\nСпециализации: {spec_info}"


class Characteristics:
    def __init__(self, strength, agility, willpower, magic, cunning, physique):
        self.strength = strength
        self.agility = agility
        self.willpower = willpower
        self.magic = magic
        self.cunning = cunning
        self.physique = physique

    def get_info(self):
        return f"Характеристики:\nСила: {self.strength}\nЛовкость: {self.agility}\nСила воли: {self.willpower}\nМагия: {self.magic}\nХитрость: {self.cunning}\nТелосложение: {self.physique}"


class Complexity:
    def __init__(self, easy, normal, difficult):
        self.easy = easy
        self.normal = normal
        self.difficult = difficult

    def get_info(self):
        if self.easy:
            difficulty = "Легкая"
        elif self.normal:
            difficulty = "Нормальная"
        elif self.difficult:
            difficulty = "Сложная"
        else:
            difficulty = "Не определена"
        return f"Сложность: {difficulty}"


class FullPlayer:
    def __init__(self, race, gender, clas, biography,
                 eyes, hair, skin, ears, nose, mouth,
                 coercion, stealing, trap_making, survival, herbalism, poison_making, combat_training, combat_tactics,
                 rogue, warrior, dual_weapon, archery, weapon_and_shield, two_handed,
                 strength, agility, willpower, magic, cunning, physique,
                 easy, normal, difficult,
                 Arcane=0, Primal=0, Creation=0, Spirit=0, Entropy=0, Specializations=None):

        self.race = race

        if race == "Человек":
            self.player = People(gender, clas, biography)
        elif race == "Эльф":
            self.player = Elf(gender, clas, biography)
        elif race == "Гном":
            self.player = Gnom(gender, clas, biography)
        else:
            self.player = Player(gender, clas, biography)

        self.appearance = Kind(eyes, hair, skin, ears, nose, mouth)
        self.passives = Passive(coercion, stealing, trap_making, survival, herbalism,
                                poison_making, combat_training, combat_tactics)
        self.attributes = Atributes(rogue, warrior, dual_weapon, archery,
                                    weapon_and_shield, two_handed)
        self.stats = Characteristics(strength, agility, willpower, magic, cunning, physique)
        self.difficulty = Complexity(easy, normal, difficult)
        self.spells = Spells(Arcane, Primal, Creation, Spirit, Entropy, Specializations or [])

    def get_full_info(self):
        info = f"=== ХАРАКТЕРИСТИКИ ПЕРСОНАЖА ===\n\n"
        info += f"Раса: {self.race}\n"
        info += f"{self.player.get_info()}\n\n"
        info += f"{self.appearance.get_info()}\n\n"
        info += f"{self.passives.get_info()}\n\n"
        info += f"{self.attributes.get_info()}\n\n"
        info += f"{self.stats.get_info()}\n\n"
        info += f"{self.difficulty.get_info()}\n\n"
        info += f"{self.spells.get_info()}\n\n"
        info += "=" * 40
        return info


class Inventory:
    def __init__(self, head=None, torso=None, gloves=None, rings=None, shoes=None,
                 necklace=None, legs=None, weapon_1=None, weapon_2=None):
        self.head = head
        self.torso = torso
        self.gloves = gloves
        self.rings = rings
        self.shoes = shoes
        self.necklace = necklace
        self.legs = legs
        self.weapon_1 = weapon_1
        self.weapon_2 = weapon_2
        self.space = []

    def add_space(self, message):
        bot.send_message(message.chat.id, "Введите объект который хотите добавить")
        bot.register_next_step_handler(message, self.process_add_item)

    def process_add_item(self, message):
        thing = message.text
        self.space.append(thing)
        bot.send_message(message.chat.id, f"Объект '{thing}' добавлен в инвентарь")

    def set_head(self, message):
        bot.send_message(message.chat.id, "Введите головной убор:")
        bot.register_next_step_handler(message, self.process_set_head)

    def process_set_head(self, message):
        self.head = message.text
        bot.send_message(message.chat.id, f"Головной убор установлен: {self.head}")

    def set_torso(self, message):
        bot.send_message(message.chat.id, "Введите нагрудник:")
        bot.register_next_step_handler(message, self.process_set_torso)

    def process_set_torso(self, message):
        self.torso = message.text
        bot.send_message(message.chat.id, f"Нагрудник установлен: {self.torso}")

    def set_gloves(self, message):
        bot.send_message(message.chat.id, "Введите перчатки:")
        bot.register_next_step_handler(message, self.process_set_gloves)

    def process_set_gloves(self, message):
        self.gloves = message.text
        bot.send_message(message.chat.id, f"Перчатки установлены: {self.gloves}")

    def set_rings(self, message):
        bot.send_message(message.chat.id, "Введите кольца (через запятую):")
        bot.register_next_step_handler(message, self.process_set_rings)

    def process_set_rings(self, message):
        if message.text:
            self.rings = [ring.strip() for ring in message.text.split(",")]
            bot.send_message(message.chat.id, f"Кольца установлены: {', '.join(self.rings)}")
        else:
            self.rings = None
            bot.send_message(message.chat.id, "Кольца сняты")

    def set_shoes(self, message):
        bot.send_message(message.chat.id, "Введите обувь:")
        bot.register_next_step_handler(message, self.process_set_shoes)

    def process_set_shoes(self, message):
        self.shoes = message.text
        bot.send_message(message.chat.id, f"Обувь установлена: {self.shoes}")

    def set_necklace(self, message):
        bot.send_message(message.chat.id, "Введите ожерелье:")
        bot.register_next_step_handler(message, self.process_set_necklace)

    def process_set_necklace(self, message):
        self.necklace = message.text
        bot.send_message(message.chat.id, f"Ожерелье установлено: {self.necklace}")

    def set_legs(self, message):
        bot.send_message(message.chat.id, "Введите поножи:")
        bot.register_next_step_handler(message, self.process_set_legs)

    def process_set_legs(self, message):
        self.legs = message.text
        bot.send_message(message.chat.id, f"Поножи установлены: {self.legs}")

    def set_weapon_1(self, message):
        bot.send_message(message.chat.id, "Введите основное оружие:")
        bot.register_next_step_handler(message, self.process_set_weapon_1)

    def process_set_weapon_1(self, message):
        self.weapon_1 = message.text
        bot.send_message(message.chat.id, f"Основное оружие установлено: {self.weapon_1}")

    def set_weapon_2(self, message):
        bot.send_message(message.chat.id, "Введите дополнительное оружие:")
        bot.register_next_step_handler(message, self.process_set_weapon_2)

    def process_set_weapon_2(self, message):
        self.weapon_2 = message.text
        bot.send_message(message.chat.id, f"Дополнительное оружие установлено: {self.weapon_2}")

    def show_inventory(self, message):
        inventory_info = "=== ИНВЕНТАРЬ ===\n\n"
        inventory_info += f"Головной убор: {self.head or 'Нет'}\n"
        inventory_info += f"Нагрудник: {self.torso or 'Нет'}\n"
        inventory_info += f"Перчатки: {self.gloves or 'Нет'}\n"
        inventory_info += f"Кольца: {', '.join(self.rings) if self.rings else 'Нет'}\n"
        inventory_info += f"Обувь: {self.shoes or 'Нет'}\n"
        inventory_info += f"Ожерелье: {self.necklace or 'Нет'}\n"
        inventory_info += f"Поножи: {self.legs or 'Нет'}\n"
        inventory_info += f"Основное оружие: {self.weapon_1 or 'Нет'}\n"
        inventory_info += f"Дополнительное оружие: {self.weapon_2 or 'Нет'}\n\n"
        inventory_info += f"Дополнительные предметы ({len(self.space)}):\n"
        if self.space:
            for i, item in enumerate(self.space, 1):
                inventory_info += f"{i}. {item}\n"
        else:
            inventory_info += "Нет предметов\n"
        inventory_info += "=" * 40
        bot.send_message(message.chat.id, inventory_info)


# Глобальная переменная для хранения созданного персонажа
created_player = None
player_inventory = Inventory()


@bot.message_handler(commands=['start'])
def start_command(message):
    helper = Helper()
    helper.hello(message)
    helper.help(message)
    bot.send_message(message.chat.id, "Для создания персонажа используйте команду /create_character")


@bot.message_handler(commands=['create_character'])
def create_character(message):
    bot.send_message(message.chat.id, "Начинаем создание персонажа!")
    bot.send_message(message.chat.id, "Введите расу (Человек, Гном, Эльф):")
    bot.register_next_step_handler(message, process_race)


def process_race(message):
    race = message.text
    user_data = {'race': race}
    bot.send_message(message.chat.id, "Введите пол (Мужчина, Женщина):")
    bot.register_next_step_handler(message, process_gender, user_data)


def process_gender(message, user_data):
    user_data['gender'] = message.text
    bot.send_message(message.chat.id, "Введите класс (Маг, Воин, Разбойник):")
    bot.register_next_step_handler(message, process_class, user_data)


def process_class(message, user_data):
    user_data['clas'] = message.text
    bot.send_message(message.chat.id,
                     "Введите биографию (Знатный человек, Маг, Долийский эльф, Городской эльф, Знатный гном, Гном-простолюдин):")
    bot.register_next_step_handler(message, process_biography, user_data)


def process_biography(message, user_data):
    user_data['biography'] = message.text
    bot.send_message(message.chat.id, "Введите цвет глаз:")
    bot.register_next_step_handler(message, process_eyes, user_data)


def process_eyes(message, user_data):
    user_data['eyes'] = message.text
    bot.send_message(message.chat.id, "Введите цвет волос:")
    bot.register_next_step_handler(message, process_hair, user_data)


def process_hair(message, user_data):
    user_data['hair'] = message.text
    bot.send_message(message.chat.id, "Введите цвет кожи:")
    bot.register_next_step_handler(message, process_skin, user_data)


def process_skin(message, user_data):
    user_data['skin'] = message.text
    bot.send_message(message.chat.id, "Введите форму ушей:")
    bot.register_next_step_handler(message, process_ears, user_data)


def process_ears(message, user_data):
    user_data['ears'] = message.text
    bot.send_message(message.chat.id, "Введите форму носа:")
    bot.register_next_step_handler(message, process_nose, user_data)


def process_nose(message, user_data):
    user_data['nose'] = message.text
    bot.send_message(message.chat.id, "Введите форму рта:")
    bot.register_next_step_handler(message, process_mouth, user_data)


def process_mouth(message, user_data):
    user_data['mouth'] = message.text
    # Инициализируем счетчик очков
    user_data['points_left'] = 50
    bot.send_message(message.chat.id, "Теперь введите характеристики (числовые значения):")
    bot.send_message(message.chat.id, f"У вас есть {user_data['points_left']} очков на все характеристики.")
    bot.send_message(message.chat.id, "Введите Принуждение (число):")
    bot.register_next_step_handler(message, process_coercion, user_data)


def process_coercion(message, user_data):
    try:
        value = int(message.text)
        # Проверяем, хватает ли очков
        if value > user_data['points_left']:
            bot.send_message(message.chat.id, f"Недостаточно очков! Осталось: {user_data['points_left']}")
            bot.send_message(message.chat.id, "Введите Принуждение (число):")
            bot.register_next_step_handler(message, process_coercion, user_data)
            return

        user_data['coercion'] = value
        user_data['points_left'] -= value
        bot.send_message(message.chat.id, f"Осталось очков: {user_data['points_left']}")
        bot.send_message(message.chat.id, "Введите Кражу (число):")
        bot.register_next_step_handler(message, process_stealing, user_data)
    except ValueError:
        bot.send_message(message.chat.id, "Пожалуйста, введите число!")
        bot.register_next_step_handler(message, process_coercion, user_data)


def process_stealing(message, user_data):
    try:
        value = int(message.text)
        if value > user_data['points_left']:
            bot.send_message(message.chat.id, f"Недостаточно очков! Осталось: {user_data['points_left']}")
            bot.send_message(message.chat.id, "Введите Кражу (число):")
            bot.register_next_step_handler(message, process_stealing, user_data)
            return

        user_data['stealing'] = value
        user_data['points_left'] -= value
        bot.send_message(message.chat.id, f"Осталось очков: {user_data['points_left']}")
        bot.send_message(message.chat.id, "Введите Создание ловушек (число):")
        bot.register_next_step_handler(message, process_trap_making, user_data)
    except ValueError:
        bot.send_message(message.chat.id, "Пожалуйста, введите число!")
        bot.register_next_step_handler(message, process_stealing, user_data)


def process_trap_making(message, user_data):
    try:
        value = int(message.text)
        if value > user_data['points_left']:
            bot.send_message(message.chat.id, f"Недостаточно очков! Осталось: {user_data['points_left']}")
            bot.send_message(message.chat.id, "Введите Создание ловушек (число):")
            bot.register_next_step_handler(message, process_trap_making, user_data)
            return

        user_data['trap_making'] = value
        user_data['points_left'] -= value
        bot.send_message(message.chat.id, f"Осталось очков: {user_data['points_left']}")
        bot.send_message(message.chat.id, "Введите Выживание (число):")
        bot.register_next_step_handler(message, process_survival, user_data)
    except ValueError:
        bot.send_message(message.chat.id, "Пожалуйста, введите число!")
        bot.register_next_step_handler(message, process_trap_making, user_data)


def process_survival(message, user_data):
    try:
        value = int(message.text)
        if value > user_data['points_left']:
            bot.send_message(message.chat.id, f"Недостаточно очков! Осталось: {user_data['points_left']}")
            bot.send_message(message.chat.id, "Введите Выживание (число):")
            bot.register_next_step_handler(message, process_survival, user_data)
            return

        user_data['survival'] = value
        user_data['points_left'] -= value
        bot.send_message(message.chat.id, f"Осталось очков: {user_data['points_left']}")
        bot.send_message(message.chat.id, "Введите Гербализм (число):")
        bot.register_next_step_handler(message, process_herbalism, user_data)
    except ValueError:
        bot.send_message(message.chat.id, "Пожалуйста, введите число!")
        bot.register_next_step_handler(message, process_survival, user_data)


def process_herbalism(message, user_data):
    try:
        value = int(message.text)
        if value > user_data['points_left']:
            bot.send_message(message.chat.id, f"Недостаточно очков! Осталось: {user_data['points_left']}")
            bot.send_message(message.chat.id, "Введите Гербализм (число):")
            bot.register_next_step_handler(message, process_herbalism, user_data)
            return

        user_data['herbalism'] = value
        user_data['points_left'] -= value
        bot.send_message(message.chat.id, f"Осталось очков: {user_data['points_left']}")
        bot.send_message(message.chat.id, "Введите Создание ядов (число):")
        bot.register_next_step_handler(message, process_poison_making, user_data)
    except ValueError:
        bot.send_message(message.chat.id, "Пожалуйста, введите число!")
        bot.register_next_step_handler(message, process_herbalism, user_data)


def process_poison_making(message, user_data):
    try:
        value = int(message.text)
        if value > user_data['points_left']:
            bot.send_message(message.chat.id, f"Недостаточно очков! Осталось: {user_data['points_left']}")
            bot.send_message(message.chat.id, "Введите Создание ядов (число):")
            bot.register_next_step_handler(message, process_poison_making, user_data)
            return

        user_data['poison_making'] = value
        user_data['points_left'] -= value
        bot.send_message(message.chat.id, f"Осталось очков: {user_data['points_left']}")
        bot.send_message(message.chat.id, "Введите Боевую подготовку (число):")
        bot.register_next_step_handler(message, process_combat_training, user_data)
    except ValueError:
        bot.send_message(message.chat.id, "Пожалуйста, введите число!")
        bot.register_next_step_handler(message, process_poison_making, user_data)


def process_combat_training(message, user_data):
    try:
        value = int(message.text)
        if value > user_data['points_left']:
            bot.send_message(message.chat.id, f"Недостаточно очков! Осталось: {user_data['points_left']}")
            bot.send_message(message.chat.id, "Введите Боевую подготовку (число):")
            bot.register_next_step_handler(message, process_combat_training, user_data)
            return

        user_data['combat_training'] = value
        user_data['points_left'] -= value
        bot.send_message(message.chat.id, f"Осталось очков: {user_data['points_left']}")
        bot.send_message(message.chat.id, "Введите Боевую тактику (число):")
        bot.register_next_step_handler(message, process_combat_tactics, user_data)
    except ValueError:
        bot.send_message(message.chat.id, "Пожалуйста, введите число!")
        bot.register_next_step_handler(message, process_combat_training, user_data)


def process_combat_tactics(message, user_data):
    try:
        value = int(message.text)
        if value > user_data['points_left']:
            bot.send_message(message.chat.id, f"Недостаточно очков! Осталось: {user_data['points_left']}")
            bot.send_message(message.chat.id, "Введите Боевую тактику (число):")
            bot.register_next_step_handler(message, process_combat_tactics, user_data)
            return

        user_data['combat_tactics'] = value
        user_data['points_left'] -= value
        bot.send_message(message.chat.id, f"Осталось очков: {user_data['points_left']}")
        bot.send_message(message.chat.id, "Введите Разбойник (число):")
        bot.register_next_step_handler(message, process_rogue, user_data)
    except ValueError:
        bot.send_message(message.chat.id, "Пожалуйста, введите число!")
        bot.register_next_step_handler(message, process_combat_tactics, user_data)


def process_rogue(message, user_data):
    try:
        value = int(message.text)
        if value > user_data['points_left']:
            bot.send_message(message.chat.id, f"Недостаточно очков! Осталось: {user_data['points_left']}")
            bot.send_message(message.chat.id, "Введите Разбойник (число):")
            bot.register_next_step_handler(message, process_rogue, user_data)
            return

        user_data['rogue'] = value
        user_data['points_left'] -= value
        bot.send_message(message.chat.id, f"Осталось очков: {user_data['points_left']}")
        bot.send_message(message.chat.id, "Введите Воин (число):")
        bot.register_next_step_handler(message, process_warrior, user_data)
    except ValueError:
        bot.send_message(message.chat.id, "Пожалуйста, введите число!")
        bot.register_next_step_handler(message, process_rogue, user_data)


def process_warrior(message, user_data):
    try:
        value = int(message.text)
        if value > user_data['points_left']:
            bot.send_message(message.chat.id, f"Недостаточно очков! Осталось: {user_data['points_left']}")
            bot.send_message(message.chat.id, "Введите Воин (число):")
            bot.register_next_step_handler(message, process_warrior, user_data)
            return

        user_data['warrior'] = value
        user_data['points_left'] -= value
        bot.send_message(message.chat.id, f"Осталось очков: {user_data['points_left']}")
        bot.send_message(message.chat.id, "Введите Двойное оружие (число):")
        bot.register_next_step_handler(message, process_dual_weapon, user_data)
    except ValueError:
        bot.send_message(message.chat.id, "Пожалуйста, введите число!")
        bot.register_next_step_handler(message, process_warrior, user_data)


def process_dual_weapon(message, user_data):
    try:
        value = int(message.text)
        if value > user_data['points_left']:
            bot.send_message(message.chat.id, f"Недостаточно очков! Осталось: {user_data['points_left']}")
            bot.send_message(message.chat.id, "Введите Двойное оружие (число):")
            bot.register_next_step_handler(message, process_dual_weapon, user_data)
            return

        user_data['dual_weapon'] = value
        user_data['points_left'] -= value
        bot.send_message(message.chat.id, f"Осталось очков: {user_data['points_left']}")
        bot.send_message(message.chat.id, "Введите Стрельбу из лука (число):")
        bot.register_next_step_handler(message, process_archery, user_data)
    except ValueError:
        bot.send_message(message.chat.id, "Пожалуйста, введите число!")
        bot.register_next_step_handler(message, process_dual_weapon, user_data)


def process_archery(message, user_data):
    try:
        value = int(message.text)
        if value > user_data['points_left']:
            bot.send_message(message.chat.id, f"Недостаточно очков! Осталось: {user_data['points_left']}")
            bot.send_message(message.chat.id, "Введите Стрельбу из лука (число):")
            bot.register_next_step_handler(message, process_archery, user_data)
            return

        user_data['archery'] = value
        user_data['points_left'] -= value
        bot.send_message(message.chat.id, f"Осталось очков: {user_data['points_left']}")
        bot.send_message(message.chat.id, "Введите Оружие и щит (число):")
        bot.register_next_step_handler(message, process_weapon_and_shield, user_data)
    except ValueError:
        bot.send_message(message.chat.id, "Пожалуйста, введите число!")
        bot.register_next_step_handler(message, process_archery, user_data)


def process_weapon_and_shield(message, user_data):
    try:
        value = int(message.text)
        if value > user_data['points_left']:
            bot.send_message(message.chat.id, f"Недостаточно очков! Осталось: {user_data['points_left']}")
            bot.send_message(message.chat.id, "Введите Оружие и щит (число):")
            bot.register_next_step_handler(message, process_weapon_and_shield, user_data)
            return

        user_data['weapon_and_shield'] = value
        user_data['points_left'] -= value
        bot.send_message(message.chat.id, f"Осталось очков: {user_data['points_left']}")
        bot.send_message(message.chat.id, "Введите Двуручное оружие (число):")
        bot.register_next_step_handler(message, process_two_handed, user_data)
    except ValueError:
        bot.send_message(message.chat.id, "Пожалуйста, введите число!")
        bot.register_next_step_handler(message, process_weapon_and_shield, user_data)


def process_two_handed(message, user_data):
    try:
        value = int(message.text)
        if value > user_data['points_left']:
            bot.send_message(message.chat.id, f"Недостаточно очков! Осталось: {user_data['points_left']}")
            bot.send_message(message.chat.id, "Введите Двуручное оружие (число):")
            bot.register_next_step_handler(message, process_two_handed, user_data)
            return

        user_data['two_handed'] = value
        user_data['points_left'] -= value
        bot.send_message(message.chat.id, f"Осталось очков: {user_data['points_left']}")
        bot.send_message(message.chat.id, "Введите Очки силы (число):")
        bot.register_next_step_handler(message, process_strength, user_data)
    except ValueError:
        bot.send_message(message.chat.id, "Пожалуйста, введите число!")
        bot.register_next_step_handler(message, process_two_handed, user_data)


def process_strength(message, user_data):
    try:
        value = int(message.text)
        if value > user_data['points_left']:
            bot.send_message(message.chat.id, f"Недостаточно очков! Осталось: {user_data['points_left']}")
            bot.send_message(message.chat.id, "Введите Очки силы (число):")
            bot.register_next_step_handler(message, process_strength, user_data)
            return

        user_data['strength'] = value
        user_data['points_left'] -= value
        bot.send_message(message.chat.id, f"Осталось очков: {user_data['points_left']}")
        bot.send_message(message.chat.id, "Введите Очки ловкости (число):")
        bot.register_next_step_handler(message, process_agility, user_data)
    except ValueError:
        bot.send_message(message.chat.id, "Пожалуйста, введите число!")
        bot.register_next_step_handler(message, process_strength, user_data)


def process_agility(message, user_data):
    try:
        value = int(message.text)
        if value > user_data['points_left']:
            bot.send_message(message.chat.id, f"Недостаточно очков! Осталось: {user_data['points_left']}")
            bot.send_message(message.chat.id, "Введите Очки ловкости (число):")
            bot.register_next_step_handler(message, process_agility, user_data)
            return

        user_data['agility'] = value
        user_data['points_left'] -= value
        bot.send_message(message.chat.id, f"Осталось очков: {user_data['points_left']}")
        bot.send_message(message.chat.id, "Введите Силу воли (число):")
        bot.register_next_step_handler(message, process_willpower, user_data)
    except ValueError:
        bot.send_message(message.chat.id, "Пожалуйста, введите число!")
        bot.register_next_step_handler(message, process_agility, user_data)


def process_willpower(message, user_data):
    try:
        value = int(message.text)
        if value > user_data['points_left']:
            bot.send_message(message.chat.id, f"Недостаточно очков! Осталось: {user_data['points_left']}")
            bot.send_message(message.chat.id, "Введите Силу воли (число):")
            bot.register_next_step_handler(message, process_willpower, user_data)
            return

        user_data['willpower'] = value
        user_data['points_left'] -= value
        bot.send_message(message.chat.id, f"Осталось очков: {user_data['points_left']}")
        bot.send_message(message.chat.id, "Введите Очки магии (число):")
        bot.register_next_step_handler(message, process_magic, user_data)
    except ValueError:
        bot.send_message(message.chat.id, "Пожалуйста, введите число!")
        bot.register_next_step_handler(message, process_willpower, user_data)


def process_magic(message, user_data):
    try:
        value = int(message.text)
        if value > user_data['points_left']:
            bot.send_message(message.chat.id, f"Недостаточно очков! Осталось: {user_data['points_left']}")
            bot.send_message(message.chat.id, "Введите Очки магии (число):")
            bot.register_next_step_handler(message, process_magic, user_data)
            return

        user_data['magic'] = value
        user_data['points_left'] -= value
        bot.send_message(message.chat.id, f"Осталось очков: {user_data['points_left']}")
        bot.send_message(message.chat.id, "Введите Очки хитрости (число):")
        bot.register_next_step_handler(message, process_cunning, user_data)
    except ValueError:
        bot.send_message(message.chat.id, "Пожалуйста, введите число!")
        bot.register_next_step_handler(message, process_magic, user_data)


def process_cunning(message, user_data):
    try:
        value = int(message.text)
        if value > user_data['points_left']:
            bot.send_message(message.chat.id, f"Недостаточно очков! Осталось: {user_data['points_left']}")
            bot.send_message(message.chat.id, "Введите Очки хитрости (число):")
            bot.register_next_step_handler(message, process_cunning, user_data)
            return

        user_data['cunning'] = value
        user_data['points_left'] -= value
        bot.send_message(message.chat.id, f"Осталось очков: {user_data['points_left']}")
        bot.send_message(message.chat.id, "Введите Телосложение (число):")
        bot.register_next_step_handler(message, process_physique, user_data)
    except ValueError:
        bot.send_message(message.chat.id, "Пожалуйста, введите число!")
        bot.register_next_step_handler(message, process_cunning, user_data)


def process_physique(message, user_data):
    try:
        user_data['physique'] = int(message.text)

        # ДОБАВЛЯЕМ ВЫБОР СЛОЖНОСТИ
        markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=3)
        btn1 = telebot.types.KeyboardButton('Легкая')
        btn2 = telebot.types.KeyboardButton('Нормальная')
        btn3 = telebot.types.KeyboardButton('Сложная')
        markup.add(btn1, btn2, btn3)

        bot.send_message(message.chat.id,
                         "Выберите сложность игры:\n1. Легкая\n2. Нормальная\n3. Сложная",
                         reply_markup=markup)
        bot.register_next_step_handler(message, process_difficulty, user_data)

    except ValueError:
        bot.send_message(message.chat.id, "Пожалуйста, введите число!")
        bot.register_next_step_handler(message, process_physique, user_data)


def process_difficulty(message, user_data):
    difficulty_choice = message.text

    # Устанавливаем флаги сложности
    if difficulty_choice == 'Легкая':
        user_data['easy'] = True
        user_data['normal'] = False
        user_data['difficult'] = False
    elif difficulty_choice == 'Нормальная':
        user_data['easy'] = False
        user_data['normal'] = True
        user_data['difficult'] = False
    elif difficulty_choice == 'Сложная':
        user_data['easy'] = False
        user_data['normal'] = False
        user_data['difficult'] = True
    else:
        bot.send_message(message.chat.id, "Пожалуйста, выберите сложность из предложенных вариантов")
        bot.register_next_step_handler(message, process_difficulty, user_data)
        return

    markup = telebot.types.ReplyKeyboardRemove()

    global created_player
    created_player = FullPlayer(
        race=user_data['race'],
        gender=user_data['gender'],
        clas=user_data['clas'],
        biography=user_data['biography'],
        eyes=user_data['eyes'],
        hair=user_data['hair'],
        skin=user_data['skin'],
        ears=user_data['ears'],
        nose=user_data['nose'],
        mouth=user_data['mouth'],
        coercion=user_data['coercion'],
        stealing=user_data['stealing'],
        trap_making=user_data['trap_making'],
        survival=user_data['survival'],
        herbalism=user_data['herbalism'],
        poison_making=user_data['poison_making'],
        combat_training=user_data['combat_training'],
        combat_tactics=user_data['combat_tactics'],
        rogue=user_data['rogue'],
        warrior=user_data['warrior'],
        dual_weapon=user_data['dual_weapon'],
        archery=user_data['archery'],
        weapon_and_shield=user_data['weapon_and_shield'],
        two_handed=user_data['two_handed'],
        strength=user_data['strength'],
        agility=user_data['agility'],
        willpower=user_data['willpower'],
        magic=user_data['magic'],
        cunning=user_data['cunning'],
        physique=user_data['physique'],
        easy=user_data['easy'],
        normal=user_data['normal'],
        difficult=user_data['difficult']
    )

    bot.send_message(message.chat.id, "Персонаж успешно создан! ✅", reply_markup=markup)
    bot.send_message(message.chat.id, created_player.get_full_info())
    bot.send_message(message.chat.id,
                     f"Проверка атрибута 'Оружие и щит': {created_player.attributes.weapon_and_shield}")

@bot.message_handler(commands=['show_player'])
def show_player(message):
    global created_player
    if created_player:
        bot.send_message(message.chat.id, created_player.get_full_info())
    else:
        bot.send_message(message.chat.id, "Персонаж еще не создан. Используйте /create_character")


@bot.message_handler(commands=['inventory'])
def inventory_menu(message):
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = telebot.types.KeyboardButton('Показать инвентарь')
    btn2 = telebot.types.KeyboardButton('Добавить предмет')
    btn3 = telebot.types.KeyboardButton('Надеть головной убор')
    btn4 = telebot.types.KeyboardButton('Надеть нагрудник')
    btn5 = telebot.types.KeyboardButton('Надеть перчатки')
    btn6 = telebot.types.KeyboardButton('Надеть кольца')
    btn7 = telebot.types.KeyboardButton('Надеть обувь')
    btn8 = telebot.types.KeyboardButton('Надеть ожерелье')
    btn9 = telebot.types.KeyboardButton('Надеть поножи')
    btn10 = telebot.types.KeyboardButton('Взять оружие 1')
    btn11 = telebot.types.KeyboardButton('Взять оружие 2')
    btn12 = telebot.types.KeyboardButton('Вернуться')
    markup.add(btn1, btn2, btn3, btn4, btn5, btn6, btn7, btn8, btn9, btn10, btn11, btn12)
    bot.send_message(message.chat.id, "Управление инвентарем:", reply_markup=markup)


@bot.message_handler(func=lambda message: True)
def handle_all_messages(message):
    global player_inventory

    if message.text == 'Показать инвентарь':
        player_inventory.show_inventory(message)
    elif message.text == 'Добавить предмет':
        player_inventory.add_space(message)
    elif message.text == 'Надеть головной убор':
        player_inventory.set_head(message)
    elif message.text == 'Надеть нагрудник':
        player_inventory.set_torso(message)
    elif message.text == 'Надеть перчатки':
        player_inventory.set_gloves(message)
    elif message.text == 'Надеть кольца':
        player_inventory.set_rings(message)
    elif message.text == 'Надеть обувь':
        player_inventory.set_shoes(message)
    elif message.text == 'Надеть ожерелье':
        player_inventory.set_necklace(message)
    elif message.text == 'Надеть поножи':
        player_inventory.set_legs(message)
    elif message.text == 'Взять оружие 1':
        player_inventory.set_weapon_1(message)
    elif message.text == 'Взять оружие 2':
        player_inventory.set_weapon_2(message)
    elif message.text == 'Вернуться':
        markup = telebot.types.ReplyKeyboardRemove()
        bot.send_message(message.chat.id, "Главное меню", reply_markup=markup)
    elif message.text == '/help':
        helper = Helper()
        helper.help(message)
    else:
        bot.send_message(message.chat.id,
                         "Используйте команды:\n/start - начать\n/create_character - создать персонажа\n/show_player - показать персонажа\n/inventory - управление инвентарем\n/help - помощь")

if __name__ == "__main__":
    print("Бот запущен...")
    bot.polling(none_stop=True)
