# Changelog

## [3.29.1](https://github.com/Aohzan/hass-prixcarburant/compare/3.29.0...3.29.1) (2026-12-30)

### Bug Fixes

* install from the release archive ([#320](https://github.com/Aohzan/hass-prixcarburant/issues/320)) ([e48045e](https://github.com/Aohzan/hass-prixcarburant/commit/e48045eb086114265c773896f3146f552f0f874a))

## [3.29.0](https://github.com/Aohzan/hass-prixcarburant/compare/3.28.1...3.29.0) (2026-11-22)

### Features

* add an option to hide the stations from the map ([#313](https://github.com/Aohzan/hass-prixcarburant/issues/313)) ([432ca35](https://github.com/Aohzan/hass-prixcarburant/commit/432ca3537dcb2bc2ad7b6d096b20aec3cd88b06e))
* add an option to turn off the "Station" prefix ([#308](https://github.com/Aohzan/hass-prixcarburant/issues/308)) ([7eb2be9](https://github.com/Aohzan/hass-prixcarburant/commit/7eb2be9e372748e88fabb2927b5b9072f4ca4ed2))
* add limit and sort options to find_nearest_stations ([#312](https://github.com/Aohzan/hass-prixcarburant/issues/312)) ([f4bea89](https://github.com/Aohzan/hass-prixcarburant/commit/f4bea89bc36b0586f8cbd9d63721543525c18d9e))

### Bug Fixes

* retry the migration of the entries after a failed upgrade ([#311](https://github.com/Aohzan/hass-prixcarburant/issues/311)) ([f700bc5](https://github.com/Aohzan/hass-prixcarburant/commit/f700bc570cf158a033ca5b2ecf5e37d7c0124d37)), closes [#297](https://github.com/Aohzan/hass-prixcarburant/issues/297)

## [3.28.1](https://github.com/Aohzan/hass-prixcarburant/compare/3.28.0...3.28.1) (2026-11-16)

### Bug Fixes

* improve the brand logos for dark themes ([3c62602](https://github.com/Aohzan/hass-prixcarburant/commit/3c62602170615da772687a898875a7547e4d249b))
* update the Eni, Migrol and Rompetrol logos ([c7dfb49](https://github.com/Aohzan/hass-prixcarburant/commit/c7dfb49ddf90aecef84f861aaafc2dd85e1bf8ee))

## [3.28.0](https://github.com/Aohzan/hass-prixcarburant/compare/3.27.0...3.28.0) (2026-11-07)

### Features

* handle the entity ID changes of Home Assistant 2026.11 ([df3aed6](https://github.com/Aohzan/hass-prixcarburant/commit/df3aed66afc0c855be2419ef63849c02daaca094))
* require Home Assistant 2026.11 ([1376dfb](https://github.com/Aohzan/hass-prixcarburant/commit/1376dfb8c7410bc6c471477a1ac5442e6672dfb8))

## [3.27.0](https://github.com/Aohzan/hass-prixcarburant/compare/3.26.6...3.27.0) (2026-10-27)

### Features

* modernize the integration for Home Assistant 2026.10 ([4b2c705](https://github.com/Aohzan/hass-prixcarburant/commit/4b2c70537bf3d7d9eccd3a540b7cd92e5b75a301))
* ship the brand images with the integration ([5f4a27d](https://github.com/Aohzan/hass-prixcarburant/commit/5f4a27d9621856b72164459c9703f8c976827219))

### Bug Fixes

* accept the fuel of the service whatever its case ([bb6f17a](https://github.com/Aohzan/hass-prixcarburant/commit/bb6f17aaee689313b7be4d1889acdae8ef4629c6))
* allow a maximum distance of 0 to only use manual stations ([3c5ca61](https://github.com/Aohzan/hass-prixcarburant/commit/3c5ca61e9280962d6ae61b1d5b6d86ff1f398396))
* fetch the prices of every station beyond the 100th ([994dcbc](https://github.com/Aohzan/hass-prixcarburant/commit/994dcbc9714ca58ac53f030c54498982678a3974))
* keep the options when adding or removing a station ([f288b16](https://github.com/Aohzan/hass-prixcarburant/commit/f288b16c37927e130cd6021a9df9701315af4bc9))
* keep the prices fetched when a batch of stations fails ([73c249c](https://github.com/Aohzan/hass-prixcarburant/commit/73c249cd3ef51c16ee4a12462a55903b3d45c897))
* load the station names without blocking the event loop ([9b7152b](https://github.com/Aohzan/hass-prixcarburant/commit/9b7152b0b8e7015a0c199629d84aa924ad99e434))
* make the prices unavailable when the API can't be reached ([f8591a7](https://github.com/Aohzan/hass-prixcarburant/commit/f8591a76f52791cd3f56e6e6feb96517e409d30c))
* manage the stations when the integration isn't loaded ([476fdaa](https://github.com/Aohzan/hass-prixcarburant/commit/476fdaa6fe504e8d7948e2fe1c71b3bba30a8a90))
* move the YAML stations to the options instead of asking to recreate the entry ([ef2de5e](https://github.com/Aohzan/hass-prixcarburant/commit/ef2de5ee372b23216bb5e1ba54b257eb67c4cfb9))
* redact the position of the stations in the diagnostics ([fae703b](https://github.com/Aohzan/hass-prixcarburant/commit/fae703b87eca441b2ff2d2e7853b8f3fdf10ad1b))
* refuse a time of 0 between two updates ([d44044b](https://github.com/Aohzan/hass-prixcarburant/commit/d44044bc975ef3406212358b1caa8190e8fa1417))
* register the station devices with string identifiers ([c73db4e](https://github.com/Aohzan/hass-prixcarburant/commit/c73db4e9592ed8cb753c7793ba533821ce5af2be))
* retry a failed update after 15 minutes ([5cb3572](https://github.com/Aohzan/hass-prixcarburant/commit/5cb35724805c98538e31c12f3655f84b6e87e640))
* retry the API requests failing with a server error ([b853cab](https://github.com/Aohzan/hass-prixcarburant/commit/b853cab3a7ef158b76ddcded7d733fa90f613bb3))
* show a rate limit as such when adding a station ([cd32218](https://github.com/Aohzan/hass-prixcarburant/commit/cd32218fe9e8bd957279429c54bfa8f85aa242a9))
* translate the aborts of the config flow ([41c990a](https://github.com/Aohzan/hass-prixcarburant/commit/41c990add7001a0f669f83cad6007c9d90b0f032))
* update at most once an hour when an interval of 0 was saved ([949eddf](https://github.com/Aohzan/hass-prixcarburant/commit/949eddf283575829cb1e1f9940e18ae6b55fa049))
* wait at least a minute after a rate limit ([0a4fa5e](https://github.com/Aohzan/hass-prixcarburant/commit/0a4fa5e8dce0af3bc924f049ae72b0e066c642f1))

## [3.26.6](https://github.com/Aohzan/hass-prixcarburant/compare/3.26.5...3.26.6) (2026-10-27)

### Bug Fixes

* allow removing manual stations unknown to the API ([#293](https://github.com/Aohzan/hass-prixcarburant/issues/293)) ([d5fb6a6](https://github.com/Aohzan/hass-prixcarburant/commit/d5fb6a65af41479609eb64dca8a0920a5430ba4b)), closes [#292](https://github.com/Aohzan/hass-prixcarburant/issues/292)

## [3.26.5](https://github.com/Aohzan/hass-prixcarburant/compare/3.26.4...3.26.5) (2026-10-07)

### Bug Fixes

* retry setup when the API is unreachable ([ee67f64](https://github.com/Aohzan/hass-prixcarburant/commit/ee67f6445be8959fa7b705c544592820427aa856))

## [3.26.4](https://github.com/Aohzan/hass-prixcarburant/compare/3.26.3...3.26.4) (2026-07-21)

### Bug Fixes

* consistency in station id ([a44f31b](https://github.com/Aohzan/hass-prixcarburant/commit/a44f31b46a78caf716ae3ff254bb734a7eaf7354))

## [3.26.3](https://github.com/Aohzan/hass-prixcarburant/compare/3.26.2...3.26.3) (2026-07-21)

### Bug Fixes

* enhance error handling and validation in config flow ([8fab865](https://github.com/Aohzan/hass-prixcarburant/commit/8fab865e9d3d67531b0ea81a82461488bfdff7f2))
* improve station lookup error handling in PrixCarburantTool ([85c58e4](https://github.com/Aohzan/hass-prixcarburant/commit/85c58e408b762e470893cc5d1109f3e726454bed))
* optimize station data retrieval and error handling in PrixCarburantTool ([515a185](https://github.com/Aohzan/hass-prixcarburant/commit/515a185829c99b1aefe6f638560ceb81335d21ba))

## [3.26.2](https://github.com/Aohzan/hass-prixcarburant/compare/3.26.1...3.26.2) (2026-06-16)

### Bug Fixes

* failed stations typing ([dd5d60a](https://github.com/Aohzan/hass-prixcarburant/commit/dd5d60a3d27cb1225b67e452bed343cb68d37aa7))

## [3.26.1](https://github.com/Aohzan/hass-prixcarburant/compare/3.26.0...3.26.1) (2026-06-14)

### Bug Fixes

* error during initialization ([f8fc6f8](https://github.com/Aohzan/hass-prixcarburant/commit/f8fc6f8a65189e176f11307b8642a455a919515d))
* int error in device registry ([39f1692](https://github.com/Aohzan/hass-prixcarburant/commit/39f1692ce3bba5eef7d85b4486827c355b0542eb))
* sensor stuck in shortage ([b90f64b](https://github.com/Aohzan/hass-prixcarburant/commit/b90f64bc1d10fdb4fa9159a427792e2598a75149))

## [3.26.0](https://github.com/Aohzan/hass-prixcarburant/compare/3.25.1...3.26.0) (2026-05-22)

### Features

* restore and keep prices if the API is unavailable ([2d4f59d](https://github.com/Aohzan/hass-prixcarburant/commit/2d4f59d47ddc5890d8b0a61197dd3dbb87dcebdd))

## [3.25.1](https://github.com/Aohzan/hass-prixcarburant/compare/3.25.0...3.25.1) (2026-05-21)

### Bug Fixes

* retry API request on exceptions ([0628941](https://github.com/Aohzan/hass-prixcarburant/commit/0628941768f10f9c6afe965f58074d92f772069e))

## [3.25.0](https://github.com/Aohzan/hass-prixcarburant/compare/3.24.1...3.25.0) (2026-05-09)

### Features

* allow local overriding of gps coordinates and improve remote stations data retriving ([add1b91](https://github.com/Aohzan/hass-prixcarburant/commit/add1b91d388d989005622cf1475d16a9c7350175))
* get stations data from osm ([bd0695c](https://github.com/Aohzan/hass-prixcarburant/commit/bd0695c6a10da827796dba7dc32782c7ad77a204))

### Bug Fixes

* error on station without name ([dcaac3a](https://github.com/Aohzan/hass-prixcarburant/commit/dcaac3ae94aa8f925cfc218266700410e5868871))
* improve station entities naming ([a3361a8](https://github.com/Aohzan/hass-prixcarburant/commit/a3361a842bcb84693a335527d50827f1f92043f5))

## [3.24.1](https://github.com/Aohzan/hass-prixcarburant/compare/3.24.0...3.24.1) (2026-05-03)

### Bug Fixes

* timezone issue by comparing date only ([#181](https://github.com/Aohzan/hass-prixcarburant/issues/181)) ([15564aa](https://github.com/Aohzan/hass-prixcarburant/commit/15564aa8d1de0cdfd477c409154d3ef1b33c4637))

## [3.24.0](https://github.com/Aohzan/hass-prixcarburant/compare/3.23.0...3.24.0) (2026-04-13)

### Features

* add station ID in sensor attributes ([171245c](https://github.com/Aohzan/hass-prixcarburant/commit/171245c7315fdcc3731101583ad6adfe09a9a52b))

### Bug Fixes

* force round prices ([#176](https://github.com/Aohzan/hass-prixcarburant/issues/176)) ([d919fcf](https://github.com/Aohzan/hass-prixcarburant/commit/d919fcf3ed676df807517db223d2b3189c0dfc97))

## [3.23.0](https://github.com/Aohzan/hass-prixcarburant/compare/3.22.0...3.23.0) (2026-04-12)

### Features

* configuration URL point directly to the station link ([689db58](https://github.com/Aohzan/hass-prixcarburant/commit/689db58bd61239ed451a10361e93a59042ddbb98))

## [3.22.0](https://github.com/Aohzan/hass-prixcarburant/compare/3.21.0...3.22.0) (2026-04-12)

### Features

* add logos into the repository ([#174](https://github.com/Aohzan/hass-prixcarburant/issues/174)) ([eecd4e2](https://github.com/Aohzan/hass-prixcarburant/commit/eecd4e24a4dfbede00af538029a31129204e41cd))

## [3.21.0](https://github.com/Aohzan/hass-prixcarburant/compare/3.20.2...3.21.0) (2026-04-10)

### Features

* add German translation ([#164](https://github.com/Aohzan/hass-prixcarburant/issues/164)) ([577a6ec](https://github.com/Aohzan/hass-prixcarburant/commit/577a6ec5f03a4dd30bb3e08c337d9f11dfd9bbe2))

## [3.20.2](https://github.com/Aohzan/hass-prixcarburant/compare/3.20.1...3.20.2) (2026-04-10)

### Bug Fixes

* invalid value in days since last update being negative ([#166](https://github.com/Aohzan/hass-prixcarburant/issues/166)) ([f6e5a9c](https://github.com/Aohzan/hass-prixcarburant/commit/f6e5a9cf22ba49c55cc8ad25eec36ce0e5b75a8d))

## [3.20.0](https://github.com/Aohzan/hass-prixcarburant/compare/3.19.0...3.20.0) (2026-04-05)

### Features

* handle temporary shortage ([#155](https://github.com/Aohzan/hass-prixcarburant/issues/155)) ([9f2286f](https://github.com/Aohzan/hass-prixcarburant/commit/9f2286f3d28b35d3915e9d42cae1bd9281b95203))

## [3.19.0](https://github.com/Aohzan/hass-prixcarburant/compare/3.18.1...3.19.0) (2026-04-04)

### Features

* change unit of sensor by €/l ([#152](https://github.com/Aohzan/hass-prixcarburant/issues/152)) ([d3e0ec6](https://github.com/Aohzan/hass-prixcarburant/commit/d3e0ec65d936c5e850b3757cf904ca66d3022c57))

## [3.18.1](https://github.com/Aohzan/hass-prixcarburant/compare/3.18.0...3.18.1) (2026-04-03)

### Bug Fixes

* revert state class because it is not supported by hass with monetary device class ([b8327f2](https://github.com/Aohzan/hass-prixcarburant/commit/b8327f2426259b6cc6cc07b9f360bd331831603e))

## [3.18.0](https://github.com/Aohzan/hass-prixcarburant/compare/3.17.0...3.18.0) (2026-04-02)

### Features

* add measurement state class on sensor ([#150](https://github.com/Aohzan/hass-prixcarburant/issues/150)) ([51797ea](https://github.com/Aohzan/hass-prixcarburant/commit/51797ea4e93d31f53be21158df094f2594fe2708))

## [3.17.0](https://github.com/Aohzan/hass-prixcarburant/compare/3.16.1...3.17.0) (2025-12-24)

### Features

* allow to add/remove stations from the UI  ([#126](https://github.com/Aohzan/hass-prixcarburant/issues/126)) ([ceb5a92](https://github.com/Aohzan/hass-prixcarburant/commit/ceb5a9272ede06af1dacf0f5588dd7615108ca38))

## [3.16.1](https://github.com/Aohzan/hass-prixcarburant/compare/3.16.0...3.16.1) (2025-11-09)

### Bug Fixes

* update brand logo URLs in tools.py ([#122](https://github.com/Aohzan/hass-prixcarburant/issues/122)) ([0ce7648](https://github.com/Aohzan/hass-prixcarburant/commit/0ce7648cb7c442fb9746160a6f3b23e0a56c6b6a))

## [3.16.0](https://github.com/Aohzan/hass-prixcarburant/compare/3.15.0...3.16.0) (2025-05-20)

### Features

* pull stations data from github on each integration loading ([d1c5768](https://github.com/Aohzan/hass-prixcarburant/commit/d1c5768600b62a0c5f303f68cd6c4f474c4d665b))

## [3.15.0](https://github.com/Aohzan/hass-prixcarburant/compare/3.14.0...3.15.0) (2025-05-19)

### Features

* Update stations_name.json ([#108](https://github.com/Aohzan/hass-prixcarburant/issues/108)) ([3d484e4](https://github.com/Aohzan/hass-prixcarburant/commit/3d484e4dfc42537d48ead4777bdc3e47e6d23763))

## [3.14.0](https://github.com/Aohzan/hass-prixcarburant/compare/3.13.0...3.14.0) (2025-05-18)

### Features

* station update ([10cde2a](https://github.com/Aohzan/hass-prixcarburant/commit/10cde2a27385a7eb798646386d0b93e6ed959290))

## [3.13.0](https://github.com/Aohzan/hass-prixcarburant/compare/3.12.0...3.13.0) (2025-05-08)

### Features

* update stations data ([#104](https://github.com/Aohzan/hass-prixcarburant/issues/104)) ([622db9e](https://github.com/Aohzan/hass-prixcarburant/commit/622db9e210686513002b78df410e0ad9055c8c57))

## [3.12.0](https://github.com/Aohzan/hass-prixcarburant/compare/3.11.0...3.12.0) (2025-05-08)

### Features

* update stations data ([#103](https://github.com/Aohzan/hass-prixcarburant/issues/103)) ([9ec1959](https://github.com/Aohzan/hass-prixcarburant/commit/9ec19593f403559fe138dca2982edda5844fedfd))

## [3.11.0](https://github.com/Aohzan/hass-prixcarburant/compare/3.10.2...3.11.0) (2025-05-06)

### Features

* add station 38490012 ([#101](https://github.com/Aohzan/hass-prixcarburant/issues/101)) ([f459999](https://github.com/Aohzan/hass-prixcarburant/commit/f4599996a87c6cdcd86a14f0bfaefe43294b4fc9))

## [3.10.2](https://github.com/Aohzan/hass-prixcarburant/compare/3.10.1...3.10.2) (2025-04-28)

### Bug Fixes

* Update in stations_name.json and update in tools.py ([#100](https://github.com/Aohzan/hass-prixcarburant/issues/100)) ([97f4e7b](https://github.com/Aohzan/hass-prixcarburant/commit/97f4e7b0e9d17f55ee6b1c57c10f48a5fc273024))

## [3.10.1](https://github.com/Aohzan/hass-prixcarburant/compare/3.10.0...3.10.1) (2025-04-28)

### Bug Fixes

* Update station Pontault & Ferrieres ([#99](https://github.com/Aohzan/hass-prixcarburant/issues/99)) ([884f921](https://github.com/Aohzan/hass-prixcarburant/commit/884f92110fee0fe02f01008b36b1a71181b8cf98))

## [3.10.0](https://github.com/Aohzan/hass-prixcarburant/compare/3.9.1...3.10.0) (2025-04-24)

### Features

* add option to ignore API's certificate verification ([#97](https://github.com/Aohzan/hass-prixcarburant/issues/97)) ([b28e90b](https://github.com/Aohzan/hass-prixcarburant/commit/b28e90b09e9f586995519baa8ba10401e44d832e))

## [3.9.1](https://github.com/Aohzan/hass-prixcarburant/compare/3.9.0...3.9.1) (2025-04-24)

### Bug Fixes

* options configflow error ([2ecd341](https://github.com/Aohzan/hass-prixcarburant/commit/2ecd341a53e8eedbae77b065bbe52d7063616762))

## [3.9.0](https://github.com/Aohzan/hass-prixcarburant/compare/3.8.2...3.9.0) (2025-04-22)

### Features

* add release ([4da949d](https://github.com/Aohzan/hass-prixcarburant/commit/4da949d9c39f5bb2e639ab7745d7fbf02229ec68))

## 3.8.2

* Fix deprecated code

## 3.8.1

* Fix error when attribues is empty

## 3.8.0

* Normalize name, address and city of stations if put in uppercase or lowercase exclusively
* Allow to override station data from local file (address, postal code, city, brand, logo)
* Add fuel type on sensor attributes
* Add icon for service
* Sensor entity will now restore last value after a restart if price is not available

## 3.7.0

* Add lat/lon to the output of the service call

## 3.6.0

* Fix event loop warning
* Move entity picture in tools

## 3.5.6

* Update stations

## 3.5.5

* Update stations

## 3.5.4

* fix changed API URL (revert to 3.5.1)

## 3.5.3

* add E.Leclerc Violaines

## 3.5.2

* fix changed API URL

## 3.5.1

* fix Auchan and Carrefour icons

## 3.5.0

* add icon for service

## 3.4.1

* fix station id

## 3.4.0

* Update stations and logo db

## 3.3.1

* Fix config flow migration to 3.2.0 version

## 3.3.0

* Update station and logo db

## 3.2.0

* Fix auto-update
* Add scan interval option (default to 4 hours)
* Add option to use brand logo as entity picture or not (default to yes)

## 3.1.1

* Fix the since days calculation

## 3.1.0

* Add Auchan logo

## 3.0.0

* Migrate to the last gouv API (v2.1) : fastest update as only nearest fuel station are updated
* Store stations name/brand in local file to allow update by community
* Restrict yaml configuration to static list only
* Add `brand` atribute
* Add entity pictures
* Add `button.prix_carburant_refresh_prices` entity to ask to refresh prices
* Add `prix_carburant.find_nearest_stations` service "Prix Carburant: Trouver les stations proches"

## 2.5.0

* Replace `async_setup_platforms` deprecated method
* Bump requirement

## 2.4.0

* Add `days_since_last_update` attribute

## 2.3.0

* Added in HACS
* Update distance calcul function
* Add distance in attributes

## 2.2.2

* Fix current fuel selected in options

## 2.2.1

* Fix updated date

## 2.2.0

* Add latitude, longitude and last update date in attributes
* Allow to select some fuels

## 2.1.0

* Add config from UI
* Get stations from home location

## 2.0.0

* Refactor from upstram
* Add config flow w/ device management
* One sensor by fuel
* Only from yaml for now
