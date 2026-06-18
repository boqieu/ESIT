
from lxml import etree, objectify


def xsd(xsd, filename):
        """
        Look at schema, validation, conform, structure, content, etc...
        Code for 1.7.1
        """

        # syntax check against XSD for file format

        schema = etree.XMLSchema(file=xsd)

        parser = objectify.makeparser(schema=schema)

        tree = etree.parse(filename)
        root = tree.getroot()
        is_valid=schema.validate(tree)
        database = objectify.fromstring(etree.tostring(root, encoding="UTF-8"), parser)

        dump = objectify.dump(database)
        # print(dump)
        print (is_valid)
if __name__ == '__main__':
    xsd("EtherCATInfo.xsd", "../AMSAMOTION_RS485-422-EC.xml")