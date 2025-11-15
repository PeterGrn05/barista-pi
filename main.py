from dataclasses import dataclass

@dataclass(frozen=True)
class CoffeeOrder:
    base: str
    size: str
    milk: str
    syrups: tuple[str, ...]
    sugar: int
    iced: bool
    price: float
    description: str
    
    def __str__(self) -> str:
        return self.description if self.description else f'Price: {self.price:.2f}'

class CoffeeOrderBuilder:
    
    base_price = { 'espresso': 200, 'americano': 250, 'latte': 300, 'cappuccino': 320 }
    size_multiply = { 'small': 1.0, 'medium': 1.2, 'large': 1.4 }
    milk_price = { 'none': 0.0, 'whole': 30, 'skim': 30, 'oat': 60, 'soy': 50 }
    syrup_price = 40
    ice_price = 20

    maximum_syrup = 4
    sugar_amount = (0, 5)

    base_valid = set(base_price.keys())
    size_valid = set(size_multiply.keys())
    milf_valid = set(milk_price.keys())

    def __init__(self):
        self.reset()
    
    def reset(self):
        self.base = None
        self.size = None
        self.milk = 'none'
        self.syrups = set()
        self.sugar = 0
        self.iced = False
        return self
    
    def set_base(self, base: str):
        if base not in self.base_valid:
            raise ValueError(f'Invalid base: {base}. Allowed: {self.base_valid}')
        self.base = base
        return self
    
    def set_size(self, size: str):
        if size not in self.size_valid:
            raise ValueError(f'Invalid size: {size}. Allowed: {self.size_valid}')
        self.size = size
        return self
    
    def set_milk(self, milk: str):
        if milk not in self.milf_valid:
            raise ValueError(f'Invalid milk: {milk}. Allowed: {self.milf_valid}')
        self.milk = milk
        return self
    
    def add_syrup(self, syrup_name: str):
        if len(self.syrups) >= self.maximum_syrup:
            return self
        self.syrups.add(syrup_name)
        return self
    
    def set_sugar(self, teaspoons: int):
        min_sugar_spoons, max_sugar_spoons = self.sugar_amount
        if not(min_sugar_spoons <= teaspoons <= max_sugar_spoons):
            raise ValueError(
                f'Количество сахара должно быть между {min_sugar_spoons} и {max_sugar_spoons} чайных ложек'
            )
        self.sugar = teaspoons
        return self
    
    def set_iced(self, iced: bool = True):
        self.iced = iced
        return self
    
    def clear_extras(self):
        self.milk = 'none'
        self.syrups.clear()
        self.sugar = 0
        self.iced = False
        return self
    
    def build(self):
        if self.base is None:
            raise ValueError('Основа должна быть установлена')
        if self.size is None:
            raise ValueError('Размер должен быть установлен')

        price = self.base_price[self.base]
        price *= self.size_multiply[self.size]
        price += self.milk_price[self.milk]
        price += len(self.syrups) * self.syrup_price
        if self.iced: price += self.ice_price

        description = f'{self.size} {self.base}'
        if self.milk != 'none': description += f' with {self.milk} milk'
        if self.syrups: description += f' + {', '.join(sorted(list(self.syrups)))}'
        if self.iced: description += f' (iced)'
        if self.sugar > 0: description += f' {self.sugar} tsp sugar'
        

        return CoffeeOrder(
            base = self.base,
            size = self.size,
            milk = self.milk,
            syrups = tuple(sorted(list(self.syrups))),
            sugar = self.sugar,
            iced = self.iced,
            price = price,
            description = description,
        )
