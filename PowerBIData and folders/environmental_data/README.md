# Environmental Data (Air Quality)

This folder contains data related to environmental monitoring, specifically air quality readings.

## Files:

### `sensors.csv`
*   **Description:** A dimension table listing environmental sensors.
*   **Columns:**
    *   `SensorID`: Unique identifier for a sensor (Primary Key)
    *   `SensorType`: Type of sensor (e.g., Air Quality, Temperature)
    *   `InstallationDate`: Date the sensor was installed
    *   `GeographyID`: Foreign Key linking to `csv_data/geography.csv`

### `air_quality_readings.csv`
*   **Description:** A fact table tracking air quality measurements from sensors.
*   **Columns:**
    *   `ReadingID`: Unique identifier for a reading (Primary Key)
    *   `Date`: Date of the reading (Foreign Key linking to `csv_data/calendar.csv`'s `Date`)
    *   `SensorID`: Foreign Key linking to `sensors.csv`
    *   `Pollutant`: Name of the pollutant measured (e.g., PM2.5, O3)
    *   `Value`: Measured value of the pollutant
    *   `Unit`: Unit of measurement (e.g., µg/m³, ppb)
