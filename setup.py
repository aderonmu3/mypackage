from setuptools import setup, find_packages

setup(
    name='mypackage',
    version='0.1',
    packages=find_packages(exclude=['tests']),
    license='MIT',
    description='EDSA example python package',
    long_description=open('README.md').read(),
    install_requires=['numpy'],
    url='https://github.com/<aderonmu3>/<my-first-python-package>',
    author='<oyelade>',
    author_email='<oyeladenijiaderonmu@gmail.com>'
)