#!/usr/bin/env python3

import logging
import boto3

"""
Describe script here
"""


def hello_world():
    print('hello world')


def main():

    client = boto3.client('iam')
    logging.info('hi')
    hello_world()


if __name__ == "__main__":
    main()
