# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
# from itemadapter import ItemAdapter
import sqlite3

class SQLitePipeline:

    def open_spider(self,spider):
        self.con=sqlite3.connect("app_shopy.sqlite")
        self.curser=self.con.cursor()
        self.curser.execute("""CREATE  TABLE IF NOT EXISTS app_shopy
                       (name TEXT,
            url TEXT UNIQUE,
            rating TEXT,
            description TEXT,
            categories TEXT,
            developer TEXT,
            developer_address TEXT ,
            developer_website TEXT
                       )""")

        self.con.commit()
    def close_spider(self,spider):
        self.con.close()
      
    def process_item(self,item,spider):
        self.curser.execute(""" INSERT OR IGNORE INTO app_shopy
                            (name,url,rating,description,categories,developer, developer_address, developer_website)
                            VALUES(?,?,?,?,?,?,?,?)

                                    """,( item.get("name"),
                                        item.get("url"),
                                        item.get("rating"),
                                           item.get("description"),
                                            ",".join(item.get("categories", [])),
                                            item.get("developer"),
                                             item.get("developer_address"),
                                            item.get("developer_website")))
        self.con.commit()
        return item


 