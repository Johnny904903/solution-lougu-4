# AT_arc220_a [ARC220A] Sum of Reciprocals of Squares

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc220_a

## 题目描述

给定一个正整数 $ N $。

请判断是否存在一个正整数序列 $ A=(A_1,A_2,\ldots,A_N) $ 满足以下所有条件，若存在，请找出任意一个满足条件的序列。

- $ 1\le A_i\le 10^6 $
- $ \displaystyle \sum_{i=1}^N \frac1{A_i^2}=1 $

本题包含 $ T $ 组测试数据，请分别求解。

## 输入格式

输入从标准输入按以下格式给出：

> $ T $  $ \text{case}_1 $  $ \text{case}_2 $  $ \vdots $  $ \text{case}_T $

每组测试数据按以下格式给出：

> $ N $

## 输出格式

按顺序输出每组测试数据的答案，各答案之间以换行符分隔。

对于每组测试数据，若不存在满足所有条件的序列 $ A $，请输出 `No`。

若存在满足所有条件的序列 $ A $，请按以下格式输出：

> Yes  $ A_1 $   $ A_2 $   $ \ldots $   $ A_N $

若存在多个满足条件的序列 $ A $，输出任意一个均可被接受。

## 样例

### 样例输入 #1

```text
4
4
2
1
17
```

### 样例输出 #1

```text
Yes
2 2 2 2
No
Yes
1
Yes
2 2 3 3 4 4 5 5 6 7 10 14 20 20 21 30 30
```

## 提示

### 样例解释 1

考虑第一组测试数据。

当 $ A=(2,2,2,2) $ 时，有 $ \displaystyle \sum_{i=1}^N\frac1{A_i^2}=\frac14+\frac14+\frac14+\frac14=1 $，可以确认该序列满足题目条件。

### 数据范围

- $ 1\le T\le 500 $
- $ 1\le N\le 10^5 $
- 所有测试用例中 $ N $ 的总和不超过 $ 10^5 $。
- 所有输入值均为整数。

由 Qwen3.6-Plus 进行翻译。

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解：AT_arc220_a [ARC220A] Sum of Reciprocals of Squares

- 作者：ysw_2029（UID 1695715）
- 发布时间：2026-05-19 09:32
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/sb89wddk

只会写 A，还是太菜了。

---

首先，我们注意力惊人的发现 $\frac{1}{a^2}=\frac{1}{4a^2}+\frac{1}{4a^2}+\frac{1}{4a^2}+\frac{1}{4a^2}$。也就是说，**如果一个合法序列 $A$ 中含有数字 $a$，则将这个数换为四个 $2a$ 也是合法的。**

注意到我们这样构造会使序列长度增加 $3$，也就是说，**如果长度为 $n$ 存在一种合法的构造，那么长度为 $n+3$ 也存在一种合法的构造。** 而且这是容易构造的。

显然 $A=\{1\}$ 是合法的。所以所有 $n\mod3=1$ 的数都是合法的。

随后我们再次注意力惊人的发现 $\frac{1}{4}=\frac{1}{9}+\frac{1}{9}+\frac{1}{36}$，也就是说 $2$ 可以换为 $3$，$3$，$6$。

因为 $A=\{2,2,2,2\}$ 是合法的，所以 $A=\{2,2,2,3,3,6\}$ 和 $A=\{2,2,3,3,3,3,6,6\}$ 也是合法的。而注意到这两个序列的长度 $n\mod3$ 分别等于 $0$、$2$，所以我们只需要对模 $3$ 的余数进行分讨即可。

至于构造方式，我们用优先队列存一下所有数，每次取出最小的数，将他删掉并往优先队列里加入四个这个数乘二的值。

似乎没有什么值得特别注意的地方。

:::success[AC code]

```
#include<bits/stdc++.h>
using namespace std;
int t,n;
priority_queue<int,vector<int>,greater<int> >q;
inline void work()noexcept
{
	cin>>n;
	if(n%3==0)
	{
		if(n<6)
		{
			puts("No");
			return;
		}
		q.push(2),q.push(2),q.push(2),q.push(3),q.push(3),q.push(6);
		puts("Yes");
		while(q.size()<n)
		{
			int x=q.top();
			q.pop();
			for(int i=1;i<=4;i++)q.push(x<<1);
		}
		while(!q.empty())
		{
			cout<<q.top()<<' ';
			q.pop();
		}
		cout<<endl;
		return;
	}
	if(n%3==1)
	{
		puts("Yes"),q.push(1);
		while(q.size()<n)
		{
			int x=q.top();
			q.pop();
			for(int i=1;i<=4;i++)q.push(x<<1);
		}
		while(!q.empty())
		{
			cout<<q.top()<<' ';
			q.pop();
		}
		cout<<endl;
		return;
	}
	if(n%3==2)
	{
		if(n<8)
		{
			puts("No");
			return;
		}
		puts("Yes");
		q.push(2),q.push(2),q.push(3),q.push(3),
		q.push(3),q.push(3),q.push(6),q.push(6);
		while(q.size()<n)
		{
			int x=q.top();
			q.pop();
			for(int i=1;i<=4;i++)q.push(x<<1);
		}
		while(!q.empty())
		{
			cout<<q.top()<<' ';
			q.pop();
		}
		cout<<endl;
		return;
	}
}
signed main()
{
	cin>>t;
	while(t--)work();
	return 0;
}
```

:::

---

### 题解 2：题解：AT_arc220_a [ARC220A] Sum of Reciprocals of Squares

- 作者：xubaichuan（UID 1331997）
- 发布时间：2026-05-19 10:36
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/tw4ffaf2

很好玩的一道题，下面思路参考了官方题解。

---

我们使用『跳跃数学归纳法』的思想解决这道题。

注意到，当 $\sum_{i=1}^k \frac 1 {a_i^2} = 1$ 时，可以把 $\frac 1 {a_1^2}$ 拆成四份，即 $\sum_{i=2}^{k-1} \frac 1 {a_i^2} + \frac 1 {2 a_1^2} + \frac 1 {2 a_1^2} + \frac 1 {2 a_1^2} + \frac 1 {2 a_1^2} = 1$。所以，$n=k$ 有解时 $n=k+3$ 一定也有解。

手玩/暴力一下发现 $n=2, 3, 5$ 时无解，取 $n=1, 6, 8$ 代表模 $3$ 的三个剩余类，分别有：

* $n=1$：$A = (1)$。
* $n=6$：$A = (2, 2, 2, 3, 3, 6)$。
* $n=8$：$A = (2, 2, 3, 3, 3, 3, 6, 6)$。

按照前文的构造方式便能得到所有答案。显然，这样构造在 $n \le 10^5$ 时一定有 $a_i \le 10^6$。

代码：

```cpp
#include <bits/stdc++.h>

using namespace std;

int T, n;

int main() {
    cin >> T;
    while (T--) {
        cin >> n;
        if (n == 2 || n == 3 || n == 5) {
            cout << "No\n";
            continue;
        }
        cout << "Yes\n";

        deque<int> q;
        if (n % 3 == 1) {
            q = {1};
        } else if (n % 3 == 0) {
            q = {2, 2, 2, 3, 3, 6};
        } else {
            q = {2, 2, 3, 3, 3, 3, 6, 6};
        }
        while (q.size() < n) {
            q.insert(q.end(), 4, q.front() * 2);
            q.pop_front();
        }

        for (int a : q) {
            cout << a << ' ';
        }
        cout << '\n';
    }
    return 0;
}
```

---

### 题解 3：题解：AT_arc220_a [ARC220A] Sum of Reciprocals of Squares

- 作者：eXquisite_crYstalZ（UID 551673）
- 发布时间：2026-05-18 10:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3dhmw258

怎么有[原](https://www.luogu.com.cn/problem/P9913)啊。

发现 $\dfrac{1}{{A_i}^2}=\dfrac{1}{({2A_i})^2}+\dfrac{1}{({2A_i})^2}+\dfrac{1}{({2A_i})^2}+\dfrac{1}{({2A_i})^2}$。

所以若 $A=(A_1,A_2,\ldots,A_N)$ 是一个可行的序列，那 $A'=(A_2,A_3,\ldots,A_N,2A_1,2A_1,2A_1,2A_1)$ 也是一个可行的序列。因此若 $N$ 有答案，那 $N+3$ 也有答案。

猜测当 $N$ 足够大的时候是都能构造出来的。我们只需要分别找到 $0,1,2$ 模 $3$ 的同余类中最小的可以构造出来的 $N$。

写一份暴力打个表发现 $N=2,3,5$ 的时候是无解的，而 $N=1,6,8$ 的时候，构造如下：

- $N=1$：$A=(1)$
- $N=6$：$A=(2,2,2,3,3,6)$
- $N=8$：$A=(2,2,3,3,3,3,6,6)$

更大的 $N$ 通过递推构造出来即可，注意 $A_i$ 有大小限制，可以开个队列并优先操作时间戳靠前的数。

```cpp
#include <cstdio>
#include <iostream>
#include <cstring>
#include <algorithm>
#include <queue>

using namespace std;

int main(){
    int T;
    scanf("%d", &T);
    while(T--){
        int n;
        scanf("%d", &n);
        if(n == 2 || n == 3 || n == 5){
            puts("No");
            continue;
        }
        puts("Yes");
        queue<int> q;
        int cur;
        if(n % 3 == 1){
            q.push(1);
            cur = 1;
        }else if(n % 3 == 2){
            q.push(2);
            q.push(2);
            q.push(3);
            q.push(3);
            q.push(3);
            q.push(3);
            q.push(6);
            q.push(6);
            cur = 8;
        }else{
            q.push(2);
            q.push(2);
            q.push(2);
            q.push(3);
            q.push(3);
            q.push(6);
            cur = 6;
        }
        while(cur < n){
            int t = q.front();
            q.pop();
            for(int i = 1; i <= 4; i++) q.push(t * 2);
            cur += 3;
        }
        while(q.size()){
            int t = q.front();
            q.pop();
            printf("%d ", t);
        }
        puts("");
    }
    return 0;
}
```

:::info[打表代码]
```cpp
#include <cstdio>
#include <iostream>
#include <cstring>
#include <algorithm>

using namespace std;

typedef long long LL;

const int MAXA = 10;

LL gcd(LL a, LL b){
    if(!b) return a;
    return gcd(b, a % b);
}

LL lcm(LL a, LL b){
    return a / gcd(a, b) * b;
}

struct Frac{
    LL a, b;
    void reduct(){
        LL g = gcd(a, b);
        a /= g, b /= g;
    }
    Frac operator* (const Frac &B) const {
        Frac tmp = {a * B.a, b * B.b};
        tmp.reduct();
        return tmp;
    }
    Frac operator/ (const Frac &B) const {
        Frac tmp = {a * B.b, b * B.a};
        tmp.reduct();
        return tmp;
    }
    Frac operator+ (const Frac &B) const {
        int t = lcm(b, B.b);
        Frac tmp = {a * t / b + B.a * t / B.b, t};
        tmp.reduct();
        return tmp;
    }
    Frac operator- (const Frac &B) const {
        int t = lcm(b, B.b);
        Frac tmp = {a * t / b - B.a * t / B.b, t};
        tmp.reduct();
        return tmp;
    }
};

int n;
int ans[100];
Frac cur;
void dfs(int i, int pre){
    if(i == n){
        if(cur.a == 1 && cur.b == 1){
            for(int j = 0; j < n; j++)
                printf("%d ", ans[j]);
            exit(0);
        }
        return;
    }
    if(cur.a > cur.b) return;
    for(int j = pre; j <= MAXA; j++){
        cur = cur + (Frac){1, j * j};
        ans[i] = j;
        dfs(i + 1, j);
        cur = cur - (Frac){1, j * j};
    }
}

int main(){
    scanf("%d", &n);
    cur = {0, 1};
    dfs(0, 1);
    return 0;
}
```
:::

---

### 题解 4：题解：AT_arc220_a [ARC220A] Sum of Reciprocals of Squares

- 作者：_pig_（UID 989034）
- 发布时间：2026-05-19 09:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/c52gf3d0

$\Large\text{Solution}$

发现 $\frac{1}{x^2}=\frac{4}{(2x)^2}$，也就是可以把一个数拆成四个，所以模三同余的可以看作同一个起点，一直拆就可以了。

1. 模三余一从 $1$ 开始有解：$\{1\}$。
2. 模三余二从 $8$ 开始有解：$\{2,2,3,3,3,3,6,6\}$。
3. 模三余零从 $6$ 开始有解：$\{2,2,2,3,3,6\}$。

整体乘二数组长度会变成四倍，爆不了。

---

