import yaml
import os

class ConfigLoader:
    _config = None
    
    @classmethod
    def load_config(cls):
        if cls._config is None:
            config_path = os.path.join(os.path.dirname(__file__), '..', '..', 'config.yaml')
            with open(config_path, 'r') as f:
                cls._config = yaml.safe_load(f)
        return cls._config
    
    @classmethod
    def get_groq_model(cls):
        config = cls.load_config()
        return config.get('models', {}).get('groq_model', 'mixtral-8x7b-32768')
    
    @classmethod
    def get_temperature(cls):
        config = cls.load_config()
        return config.get('temperature', 0.1)
    
    @classmethod
    def get_embeddings_model(cls):
        config = cls.load_config()
        return config.get('embeddings', {}).get('model_name', 'sentence-transformers/all-MiniLM-L6-v2')