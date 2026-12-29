const categoryCanvas = document.getElementById('categoryRevenueChart');

const categoryChart = new Chart(categoryCanvas, {

    type: 'bar',

    data: {
        labels: ['Clothing', 'Electronics', 'Furniture'],

        datasets: [{

            label: 'Revenue (₹)',

            data: [139054.0, 165267.0, 127181.0],

            backgroundColor: [
                'red',
                'green',
                'blue'
            ],

            borderRadius: 8
        }]
    },

    options: {
        responsive: true,
        maintainAspectRatio: false
    }

    // - responsive: true makes the chart adjust to its container.
    // - maintainAspectRatio: false allows the chart to use the container's available height.

});

// ---------------------------------------------------

const monthCanvas = document.getElementById('monthRevenueChart')

const monthChart = new Chart(monthCanvas, {

    type: 'line',

    data: {
        labels: [
            'Apr 2018', 'May 2018', 'Jun 2018',
            'July 2018', 'Aug 2018', 'Sep 2018',
            'Oct 2018', 'Nov 2018', 'Dec 2018',
            'Jan 2019', 'Feb 2019', 'March 2019'
        ],

        datasets: [{

            label: 'Month Revenue (₹)',

            data: [
                32726, 28545, 23658, 12966,
                30899, 26628, 31615, 48086,
                37579, 61439, 38424, 58937
            ],

            borderColor: 'yellow',
            backgroundColor: 'black',

            tension: 0.1,
            fill: false,
            pointRadius: 8
        }]
    },

    options: {
        responsive: true,
        maintainAspectRatio: false
    }
});

// ---------------------------------------------------

const customerCanvas = document.getElementById('customerRevenueChart');

const customerChart = new Chart(customerCanvas, {

    type: 'doughnut',

    data: {
        labels: ['Yaanvi', 'Pooja', 'Abhishek', 'Surabhi', 'Soumya'],

        datasets: [{
            label: 'Customer Revenue (₹)',

            data: [9177, 9030, 8135, 6889, 6869],

            backgroundColor: ['PeachPuff', 'LightCoral', 'LightSteelBlue', 'SkyBlue', 'LightCyan'],

            borderRadius: 8
        }]
    },

    options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
            legend: {
                labels: {
                    color: 'white'
                }
            }
        }
    }
});

// ------------------------------------------------------

const profitCanvas = document.getElementById('profitChart')

const profitChart = new Chart(profitCanvas, {

    type: 'pie',

    data: {

        labels: ['Clothing', 'Electronics', 'Furniture'],

        datasets: [{

            label: 'Category Profit (₹)',

            data: [11163, 10494, 2298],

            backgroundColor: ['Purple', 'DarkCyan', 'Chocolate'],

            borderWidth: 2,
            borderColor: 'white'
        }]
    },

    options: {
        responsive: true,
        maintainAspectRatio: false
    }
});