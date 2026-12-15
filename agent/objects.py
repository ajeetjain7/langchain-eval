from pydantic import BaseModel , Field


class Answer(BaseModel):
    answer:str = Field(description="the answer that is needed for the user question")
    conversation:bool = Field(description="This is an indicator to know if the conversation" \
                            "should still continue or no. if the agent has made the decesion about the refund this should be false"
                            "if the conversation is still need more talk then its true" , default=True )



class PurchaseItems(BaseModel):
    name:str = Field(description="name of the item purchased")