import asyncio
import random
from configparser import ConfigParser

from aioload_utils import get_logger
from aioload.runner import Runner
from aioload import get_arguments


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
        req_data['params'] = random.choice(PARAMS)
        return await super().request(sem, logger, req_data)


def main():
    """Start script."""
    args = get_arguments()
    config = ConfigParser()
    config.add_section('logging')
    config.read(args.testfile)
    logger, uuid = get_logger(args, config)
    logger.info('Starting script...')

    kwargs = {
        'url': config['test']['url'],
        'method': config['test']['method'],
        'params': dict(config['params']),
    }
    asyncio.run(CustomRunner(logger, args, **kwargs).start())
    logger.info('Exiting script...')


if __name__ == '__main__':
    main()
