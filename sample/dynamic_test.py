import random

from aioload import main
from aioload.runner import Runner


PARAMS = [{
    'name': 'foo',
}, {
    'name': 'bar',
}, {
    'name': 'baz',
}]


class CustomRunner(Runner):

    async def request(self, sem, logger, req_data):
        """Updates params in a random way."""
        params = {**req_data.get('params', {}), **random.choice(PARAMS)}
        return await super().request(
            sem, logger, {**req_data, 'params': params})


if __name__ == '__main__':
    main(CustomRunner)
