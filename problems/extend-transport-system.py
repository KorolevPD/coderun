# https://coderun.yandex.ru/problem/extend-transport-system


def extend_transport_system(earth_route, moon_route):
    mothership = []

    def wrap(route, destination):
        original_transfer = route.transfer

        def transfer(self, parcel):
            original_transfer(self, parcel)

            copy = parcel.copy()
            copy['origin'] = copy['destination']
            copy['destination'] = 'Mothership'
            mothership.append(copy)

        route.transfer = transfer

    wrap(earth_route, 'Earth')
    wrap(moon_route, 'Moon')

    return mothership
