import importlib
from typing import Any, Dict
from .i18n_middleware import current_locale  # Import the context variable

class Translator:
    _instances: Dict[str, 'Translator'] = {}

    def __new__(cls) -> 'Translator':
        lang = current_locale.get()  # Get the current locale from context
        if lang not in cls._instances:
            cls._instances[lang] = super(Translator, cls).__new__(cls)
        return cls._instances[lang]

    def __init__(self):
        self.lang = current_locale.get()  # Get the current locale from context

    @classmethod
    def t(cls, key: str, **kwargs: Dict[str, Any]) -> str:
        instance = cls()  # Ensure the correct instance is used based on the current locale
        return instance.translate(key, **kwargs)

    def translate(self, key: str, **kwargs: Dict[str, Any]) -> str:
        file_key, *translation_keys = key.split('.')
        locale_module = importlib.import_module(f'app.lang.{self.lang}.{file_key}')
        translation = locale_module.locale
        for translation_key in translation_keys:
            translation = translation.get(translation_key, None)
            if translation is None:
                return f'Key {key} not found in {self.lang} locale'
        if kwargs:
            translation = translation.format(**kwargs)
        return translation