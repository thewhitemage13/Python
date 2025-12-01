class MetricEnglishConverter:
    @staticmethod
    def meters_to_feet(meters: float) -> float:
        """Конвертація з метрів у фути."""
        return meters * 3.28084

    @staticmethod
    def feet_to_meters(feet: float) -> float:
        """Конвертація з футів у метри."""
        return feet * 0.3048

    @staticmethod
    def centimeters_to_inches(cm: float) -> float:
        """Конвертація з сантиметрів у дюйми."""
        return cm / 2.54

    @staticmethod
    def inches_to_centimeters(inches: float) -> float:
        """Конвертація з дюймів у сантиметри."""
        return inches * 2.54

    @staticmethod
    def kilometers_to_miles(km: float) -> float:
        """Конвертація з кілометрів у милі."""
        return km * 0.621371

    @staticmethod
    def miles_to_kilometers(miles: float) -> float:
        """Конвертація з миль у кілометри."""
        return miles * 1.60934


print(MetricEnglishConverter.meters_to_feet(1))        
print(MetricEnglishConverter.feet_to_meters(3.28084)) 

print(MetricEnglishConverter.centimeters_to_inches(10)) 
print(MetricEnglishConverter.inches_to_centimeters(1))  

print(MetricEnglishConverter.kilometers_to_miles(1))     
print(MetricEnglishConverter.miles_to_kilometers(1))    