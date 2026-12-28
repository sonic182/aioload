"""Main module."""

from argparse import ArgumentParser
from configparser import ConfigParser

from aioload_utils import get_logger
from aioload.runner import Runner

try:
    from uvloop import run
except ImportError:
    from asyncio import run


def get_arguments():
    """Get arguments."""
    parser = ArgumentParser()
    parser.add_argument('testfile', help='Test file to be executed')
    parser.add_argument('-d', '--debug', action='store_true',
                        help='true if present')
    parser.add_argument('-v', '--verbose',
                        action='store_true', help='true if present')
    parser.add_argument('-n', '--number_of_requests', type=int,
                        default=100, help='number of requests to be done, '
                        'default: 100')
    parser.add_argument('-c', '--concurrency', type=int, default=10,
                        help='concurrency (requests at the same time), '
                        'default: 10')
    parser.add_argument('--plot', action='store_true',
                        help="draw charts if present")
    parser.add_argument('-k', '--insecure', action='store_true',
                        help='skip ssl certificates validation')
    return parser.parse_args()


def main(runner_class=Runner):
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
        'headers': dict(config['headers']),
        'sock_read': config['http'].getint('sock_read', 30),
        'sock_connect': config['http'].getint('sock_connect', 3),
        'request_timeout': config['http'].getfloat('request_timeout', 60),
    }
    runner = runner_class(logger, args, **kwargs)
    run(runner.start())
    logger.info('Exiting script...')
