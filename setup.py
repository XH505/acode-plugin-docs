تم التطوير من قبل XH505
from setuptools import setup, find_packages

# رسالة تلقائية عند الاستيراد أو التثبيت
print("تم التطوير من قبل XH505")

setup(
    name='MyPackage',
    version='0.2.0',
    description='حزمة بايثون لتجربة تشغيل وتطوير عملي',
    long_description=open('README.md', encoding='utf-8').read() if 'README.md' in locals() else '',
    long_description_content_type='text/markdown',
    author='XH505',
    author_email='you@example.com',
    url='https://github.com/username/MyPackage',
    packages=find_packages(),
    python_requires='>=3.11',
    install_requires=[
        # ضع هنا أي تبعيات مستقبلية
    ],
    keywords='google colab ipython jupyter development AI',
    classifiers=[
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: Apache Software License',
        'Operating System :: POSIX',
    ],
)
