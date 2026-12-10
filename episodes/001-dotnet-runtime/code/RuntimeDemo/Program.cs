Console.WriteLine("Inside The Code — Runtime Demo");

var order = new Order
{
    Id = 101,
    Amount = 2500m
};

ProcessOrder(order);

static void ProcessOrder(Order order)
{
    int orderId = order.Id;

    Console.WriteLine($"Processing order: {orderId}");
    Console.WriteLine($"Amount: {order.Amount:C}");
}

public sealed class Order
{
    public int Id { get; set; }
    public decimal Amount { get; set; }
}
