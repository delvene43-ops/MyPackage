from setuptools import setup, find_packages

setup(
    name='MyPackage',
    version='0.1',
    packages=find_packages(exclude=['tests*']),
    license='MIT',
    description='EDSA example python package',
    long_description=open('readme.md').read(),
    install_requires=['numpy'],
    url='https://github.com/<delvene43-ops>/<MyPackage>',
    author='<Delvene L.A. Ochieng>',
    author_email='<delvene43@gmail.com>'

)