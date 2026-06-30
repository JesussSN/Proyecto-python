import re
from dataclasses import dataclass
from typing import List, Optional

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

@dataclass
class ContactData:
    name: str
    email: str
    age: Optional[str]
    monthly_salary: Optional[str]
    message: str

    def normalized_name(self) -> str:
        return self.name.strip()

    def normalized_email(self) -> str:
        return self.email.strip().lower()

    def normalized_age(self) -> str:
        return (self.age or "").strip()

    def normalized_monthly_salary(self) -> str:
        return (self.monthly_salary or "").strip()

    def normalized_message(self) -> str:
        return self.message.strip()

    def monthly_salary_as_float(self) -> float:
        salary_text = self.normalized_monthly_salary().replace(",", ".")
        try:
            return float(salary_text)
        except ValueError:
            return 0.0

    def annual_salary(self) -> float:
        return self.monthly_salary_as_float() * 12

    def as_summary(self) -> dict:
        return {
            "name": self.normalized_name(),
            "email": self.normalized_email(),
            "age": self.normalized_age(),
            "monthly_salary": f"{self.monthly_salary_as_float():.2f}",
            "annual_salary": f"{self.annual_salary():.2f}",
            "message": self.normalized_message(),
        }

class ContactProcessor:
    def __init__(self, contact_data: ContactData):
        self.contact_data = contact_data

    def _is_email_valid(self) -> bool:
        email = self.contact_data.normalized_email()
        return bool(EMAIL_PATTERN.match(email))

    def _is_age_valid(self) -> bool:
        age_text = self.contact_data.normalized_age()
        if not age_text or not age_text.isdigit():
            return False
        return int(age_text) >= 18

    def _is_monthly_salary_valid(self) -> bool:
        salary_text = self.contact_data.normalized_monthly_salary().replace(",", ".")
        try:
            salary = float(salary_text)
        except ValueError:
            return False
        return salary > 0

    def _is_message_long_enough(self, min_length: int = 10) -> bool:
        return len(self.contact_data.normalized_message()) >= min_length

    def validate(self) -> List[str]:
        errors: List[str] = []

        if not self.contact_data.normalized_name():
            errors.append("El nombre no puede estar vacío.")

        if not self.contact_data.normalized_email():
            errors.append("El correo institucional no puede estar vacío.")
        elif not self._is_email_valid():
            errors.append("El correo institucional no tiene un formato válido.")

        if not self.contact_data.normalized_age():
            errors.append("La edad no puede estar vacía.")
        elif not self.contact_data.normalized_age().isdigit():
            errors.append("La edad debe ser un número.")
        elif not self._is_age_valid():
            errors.append("Debes ser mayor de 18 años para enviar el formulario.")

        if not self.contact_data.normalized_monthly_salary():
            errors.append("El salario mensual no puede estar vacío.")
        elif not self._is_monthly_salary_valid():
            errors.append("El salario mensual debe ser un número mayor a 0.")

        if not self.contact_data.normalized_message():
            errors.append("El mensaje no puede estar vacío.")
        elif not self._is_message_long_enough():
            errors.append("El mensaje debe tener al menos 10 caracteres.")

        return errors

    def is_valid(self) -> bool:
        return len(self.validate()) == 0

    def summary(self) -> dict:
        return self.contact_data.as_summary()
