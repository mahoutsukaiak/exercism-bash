
EXPECTED_BAKE_TIME = 40

def bake_time_remaining(horno):
    """
    recibe como argumento el tiempo que la lasagnia esta en el horno y retorna el tiempo que falta
    """
    return EXPECTED_BAKE_TIME - horno

def preparation_time_in_minutes(number_of_layers):
    """toma como argumento el numero de capas de la lasagna y retorna el tiempo necesario a hacerlas basado en que se tarde 2 minutos por capa"""
    return number_of_layers * 2

def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """toma dos argumentos el numero de capas y los minutos que la lasagnia a pasado en el horno y luego retona el tiempo que ha pasado cocinando en total, tambien se usa la segunda funcion para calcular el tiempo total de coccion de cada capa y no sigo mas por que me duele la cabeza xD"""
    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time