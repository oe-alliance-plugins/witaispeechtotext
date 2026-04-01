from setuptools import setup
import setup_translate

pkg = 'Extensions.witaispeechtotext'
setup(name='enigma2-plugin-extensions-witaispeechtotext',
       version='3.0',
       description='Vuplus wit.ai speech to text plugin',
       package_dir={pkg: 'witaispeechtotext'},
       packages=[pkg],
       package_data={pkg: ['images/*.png', '*.png', '*.xml', 'locale/*/LC_MESSAGES/*.mo']},
       cmdclass=setup_translate.cmdclass,  # for translation
      )
