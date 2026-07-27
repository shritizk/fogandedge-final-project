class Processor:


    def clean_data(self, data):

        # remove invalid data
        if "value" not in data:
            return None


        # round values
        data["value"] = round(
            data["value"],
            2
        )


        return data
