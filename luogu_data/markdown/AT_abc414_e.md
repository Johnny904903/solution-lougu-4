# AT_abc414_e [ABC414E] Count A%B=C

- 难度：提高+/省选−（difficulty=4）
- 标签：数学, 整除分块
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc414_e

## 题目描述

请计算满足以下条件的整数三元组 $(a, b, c)$ 的个数，并将结果对 $998244353$ 取模。

- $1 \leq a, b, c \leq N$。
- $a, b, c$ 互不相同。
- $a$ 除以 $b$ 的余数等于 $c$。

## 输入格式

输入从标准输入中给出，格式如下：

> $N$

## 输出格式

请输出答案，输出占一行。

## 样例

### 样例输入 #1

```text
7
```

### 样例输出 #1

```text
12
```

### 样例输入 #2

```text
441
```

### 样例输出 #2

```text
94700
```

### 样例输入 #3

```text
411111111114
```

### 样例输出 #3

```text
462474062
```

## 提示

## 限制条件

- $3 \leq N \leq 10^{12}$
- $N$ 是整数

## 样例解释 1

满足条件的整数三元组 $(a, b, c)$ 共 $12$ 组，分别为：
- $(3,2,1)$
- $(4,3,1)$
- $(5,2,1)$
- $(5,3,2)$
- $(5,4,1)$
- $(6,4,2)$
- $(6,5,1)$
- $(7,2,1)$
- $(7,3,1)$
- $(7,4,3)$
- $(7,5,2)$
- $(7,6,1)$

由 ChatGPT 4.1 翻译

## 题解（共 29 篇，已抓取 29 篇）

### 题解 1：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：fish_love_cat（UID 754021）
- 发布时间：2025-07-13 10:01
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/emfbkm09

整除分块板子，甚至不需要推导。

---

刻画合法三元组性质：

当 $a<b$，显然有 $c=a$，不合法。

于是 $a\ge b$。

当 $b\mid a$，显然有 $c=0$，不合法。

于是 $b\nmid a$。

对于任意 $a,b$ 显然都有唯一的 $c$。

---

满足限制一的组数是可以直接算的。

然后违反限制二的组数可以整除分块一下算出来。

然后做完了。

甚至把 [UVA11526](https://www.luogu.com.cn/problem/UVA11526) 粘过来改改就行。

样例三被卡精度的话记得开 `__int128`。

```cpp
#include<bits/stdc++.h>
#define int __int128
#define mod 998244353ll
using namespace std;
int read(){
    int sum=0,fish=1;
    char c=getchar_unlocked();
    while((c<'0'||c>'9')&&c!='-')c=getchar_unlocked();
    if(c=='-')fish=-1,c=getchar_unlocked();
    while(c>='0'&&c<='9')sum=sum*10+(c-'0'),c=getchar_unlocked();
    return sum*fish;
}
void print(int x){
    if(x<0)putchar_unlocked('-'),x=-x;
    if(x<10)putchar_unlocked(x+'0');
    else print(x/10),putchar_unlocked(x%10+'0');
}
void solve(){
    int n=read();
    int ans=0;
    int sq=sqrt((long long)n);
    for(int i=1;i<=sq;i++)
    ans+=n/i%mod,ans%=mod;
    ans*=2;ans%=mod;
    ans-=sq*sq%mod;ans=(ans+mod)%mod;
    print(((1ll+n)%mod*n%mod*499122177ll%mod-ans+mod)%mod);
}
signed main(){
    int t=1;
    // cin>>t;
    while(t--)solve();
    return 0;
}
```

---

### 题解 2：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：HArcturus（UID 691081）
- 发布时间：2025-07-13 13:55
- 点赞：16
- 原文链接：https://www.luogu.com.cn/article/l3gp1uvh

## 题目简述

给定正整数 $N$，统计满足以下条件的三元组 $(a, b, c)$ 的个数：

- $1 \leq a, b, c \leq N$
- $a, b, c$ 两两不同
- $a \bmod b = c$

输出方案数对 $998244353$ 取模。

## 分析题目

对于每一组 $(a, b)$，$c = a \bmod b$ 唯一确定。  
但三元组需满足两两不同，且 $c \in [1, N]$。

所以完成以下三步

1. 确定 $b$ 的范围。
2. 对于每一个 $b$，计算满足条件的 $a$ 的取值个数。
3. 枚举所有可能的 $b$，将每个 $b$ 对应的合法 $a$ 的取值个数累加，最后对答案取模后输出。

## 解题思路

### 确定 $b$ 的范围

由于题目要求 $a,b,c$ 两两不同，我们容易想到可以对 $a,b$ 大小关系进行分类讨论：

- **$a < b$**：$a \bmod b = a$，此时 $c = a$，不符“两两不同”，排除。
- **$a > b$**：$a \bmod b = c$，此时 $N \geq a > b > c \geq 0$，三者必然不同。

因此，只需考虑 $a > b$ 的情况，**即 $N \geq a > b > c \geq 0$ 的情况**。

由 $N \geq a > b > c \geq 0$ 与题目限制 $c \geq 1$，可得 $b$ 的取值范围为 $[2,N-1]$。 

### 计算满足条件的 $a$ 的取值个数

由 $N \geq a > b > c \geq 0$ 可得：对于每个 $b$，$a$ 的取值范围为 $[b+1, N]$，共 $N-b$ 个。

但还需满足 $c = a \bmod b \geq 1$，即 $a$ 不是 $b$ 的倍数（否则 $c=0$ 不合法）。  

在 $a$ 的取值范围 $[b+1, N]$ 内，$a$ 是 $b$ 的倍数的情况可以用等式表示：

$$
a = k \times b ( k \in \mathbb{Z},\ 2 \leq k \leq \left\lfloor \frac{N}{b} \right\rfloor)
$$

注释：因为 $a > b$ 所以 $k \neq 1$。

从上诉等式可知，$a$ 可以取的倍数个数为 $k \in [2,\lfloor \frac{N}{b}\rfloor]$。  
即，$a$ 是 $b$ 的倍数的个数为 $\left\lfloor \frac{N}{b} \right\rfloor - 1$。

因此，对于每个 $b$，合法 $a$ 的个数为：
$$
(N-b) - (\left\lfloor \frac{N}{b} \right\rfloor - 1)
$$

即

$$
(N-b+1) - \left\lfloor \frac{N}{b} \right\rfloor
$$

### 最终累加

综上所述，我们只需枚举 $b$ 的所有可能取值 $2 \leq b \leq N-1$，对于每个 $b$，将其对应的合法 $a$ 的个数 $(N-b+1) - \left\lfloor \frac{N}{b} \right\rfloor$ 累加起来。

因此，答案可以表示为如下求和公式：

$$
\sum_{b=2}^{N-1} \left[ (N-b+1) - \left\lfloor \frac{N}{b} \right\rfloor \right]
$$

最后，将结果对 $998244353$ 取模后输出即可。

### 代码实现

```python
n = int(input())
mod = 998244353

ans = 0
for b in range(2, n):  # 2 <= b <= n-1
    ans += (n-b+1) - n//b
print(ans % mod)
```

### 复杂度分析

时间复杂度 $O(N)$，题目 $N$ 范围 $3 \leq N \leq 10^{12}$，显然会超时。

## 优化：数论分块

分析求和公式

$$
\begin{align*}
&\sum_{b=2}^{N-1} \left[ (N-b+1) - \left\lfloor \frac{N}{b} \right\rfloor \right] \\
&= \underbrace{\sum_{b=2}^{N-1} (N-b+1)}_{\text{等差数列部分}} - \underbrace{\sum_{b=2}^{N-1} \left\lfloor \frac{N}{b} \right\rfloor}_{\text{整除分块部分}}
\end{align*}
$$

- $\sum_{b=2}^{N-1} (N-b+1)$ 部分是一个等差数列求和，可以直接用公式计算。
- $-\sum_{b=2}^{N-1} \left\lfloor \frac{N}{b} \right\rfloor$ 部分则可以通过分块优化高效计算。

### 关键思路

#### 等差数列部分

由于 $b$ 从 $2$ 到 $N-1$，$(N-b+1)$ 形成一个首项为 $N-1$，末项为 $2$，共 $N-2$ 项的等差数列。可以直接用等差数列求和公式计算：

$$
   \sum_{b=2}^{N-1} (N-b+1) = \frac{(N-2) \times (N+1)}{2}
$$

#### 整除分块部分

##### 分块的核心思想

观察到 $\left\lfloor \frac{N}{b} \right\rfloor$ 在 $b$ 的某些连续区间内取值是相同的。我们可以按照 $\left\lfloor \frac{N}{b} \right\rfloor$ 的值 $k$ 对 $b \in [2, N-1]$ 进行分块。对于每一个 $k$，计算对应区间内 $b$ 的长度，然后将区间长度与该 $k$ 的贡献相乘，累加到答案中。

##### 如何找到每个分块的区间  

设当前分块的起点为 $left$，此时 $\left\lfloor \frac{N}{left} \right\rfloor = k$。我们希望找到下一个分块的起点 $L$（$L > left$），使得 $\left\lfloor \frac{N}{L} \right\rfloor < k$，并且 $L$ 尽可能小。  
用数学式表示为：

$$
L = \min \left\{\, x \mid x > left,\;\left\lfloor \frac{N}{x} \right\rfloor < k \,\right\}
$$

进一步推导，$\left\lfloor \frac{N}{L} \right\rfloor < k \implies N < k \times L \implies L > \frac{N}{k}$，所以 $L$ 取最小的满足 $L > \frac{N}{k}$ 的整数，即

$$
L = \left\lfloor \frac{N}{k} \right\rfloor + 1
$$

最终，为了让分块区间尾不超过 $N-1$（即下一个分块区间头不超过 $N$），实际取 $L = \min\left(\left\lfloor \frac{N}{k} \right\rfloor + 1,\, N\right)$。

##### 每个分块的贡献

在 $b \in [left, L-1]$ 这个区间内，$\left\lfloor \frac{N}{b} \right\rfloor$ 的值都等于 $\left\lfloor \frac{N}{left} \right\rfloor$，区间长度为 $L - left$，所以这一段的总贡献为 $(L - left) \times \left\lfloor \frac{N}{left} \right\rfloor$。

##### 循环推进

每次处理完一个分块后，将 $left$ 更新为 $L$，继续处理下一个分块。这个过程一直进行，直到分块的起点 $left$ 超过 $N-1$，即循环条件为 $left < N$。

### 最终实现

```python
n = int(input())
mod = 998244353

ans = 0

# 计算等差数列和部分：(n-b+1) 从 b=2 到 b=n-1
# 即首项为 n-1，末项为 2，共 n-2 项
ans += (n - 2) * (n + 1) // 2

# 分块计算 n//b 的和
# 分块区间在 [2, n-1]，注意边界处理
left = 2  # 当前分块区间的起点
while left < n:
    k = n // left  # 当前分块内 n//b 的值
    L = min(n // k + 1, n)  # 下一个分块区间的起点，当前分块区间的终点+1，不能超过 n
    ans -= (L - left) * k   # 区间长度*贡献
    left = L                # 移动到下一个分块的起点

print(ans % mod)
```

---

### 题解 3：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：_Love_Cat_（UID 1042986）
- 发布时间：2026-07-24 20:39
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/s98v6bpo

显然可得：$1\leq c < b < a \leq N$。

已经知道 $a$、$b$ 的情况下，$c$ 是确定的。显然正~~男~~难则反，我们可以用总情况减去不合法情况。不合法的情况显然是 $a$ 为 $b$ 的倍数，因为此时 $c$ 就是 0 了。则情况数为 $\begin{pmatrix} 2 \\ n \\ \end{pmatrix}-\sum_{i=1}^n \lfloor \frac{n}{i}\rfloor$。后半部分可以用整除分块来计算。
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long LL;
typedef __int128 LLL;
#define AC return 0;
#define IL inline
#define MOD 998244353
#define inv2 499122177
LL n, ans = 0;
IL void work()
{
	cin >> n;
	ans = (n % MOD) * ((n + 1) % MOD) % MOD * inv2 % MOD;
	for (LL l = 1; l < n; )
	{
		LL q = n / l, r = n / q;
		ans = (ans - (r - l + 1) * q % MOD + MOD) % MOD;
		l = r + 1;
	}
	cout << ans << '\n';
}
int main() {work(); AC}
```

---

### 题解 4：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：WilliamFranklin（UID 330901）
- 发布时间：2025-07-13 13:57
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/pyz1mww0

### Solution

将问题转化成：

$$
\text{ans} = \sum_{i = 1}^n{(n - i + 1)} + \sum_{i = 1}^n{\lfloor\frac{n}{i}\rfloor}
$$

前面一坨可以直接算，就变成：

$$
\text{ans} = \frac{n(n + 1)}{2} + \sum_{i = 1}^n{\lfloor\frac{n}{i}\rfloor}
$$

问题就在于求出后面这一坨。对于 $1 \le i \le \sqrt{n}$ 时，我们可以直接暴力算；当 $\sqrt{n} < i \le n$ 时，考虑共有 $\sqrt{n}$ 个值，所以我们计算出每一种值的个数即可。有一点细节问题，具体看下代码。

```cpp
long long sum = n % mod * ((n + 1) % mod) % mod * quickpow(2, mod - 2, mod) % mod;
long long B = sqrt(n);
For(i, 1, n / (B + 1)) sum = (sum - (n / i) % mod + mod) % mod; 
Dec(i, B, 1) {
  long long l = n / i;
  long long r = n / (i + 1);
  long long sum1 = (l - r) % mod * i % mod;
  sum = (sum - sum1 + mod) % mod;
}
```

---

### 题解 5：ABC414 E - Count A%B=C 题解

- 作者：DrAlfred（UID 583610）
- 发布时间：2025-07-13 08:41
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/uoqlyyn1

摘要：整除分块

[传送门：https://www.luogu.com.cn/problem/AT_abc414_e](https://www.luogu.com.cn/problem/AT_abc414_e)

## 题意

给定正整数 $n$，询问有多少个三元组 $(a, b, c)$ 满足 $1 \leq a, b, c \leq n$，$a, b, c$ 互不相同且 $a \bmod b = c$，答案对 $998244353$ 取模。

## 分析思路

考虑实际上有效的三元组是 $O(n^2)$ 级别的，因为确定了 $a, b$ 就能唯一确定 $c$，但是为什么答案不恰好 $n^2$ 呢？一种情况是 $a \bmod b = 0$，此时 $c = 0$，不满足 $c \ge 1$ 的条件；还有一种情况是 $a < b$，此时 $a = c$，不满足 $a \neq c$ 的条件。注意 $b = c$ 不可能，而 $a \bmod b = 0$ 包含了 $a = b$ 的情况。

因此对于某个 $b$，它对应的答案就是 $n - \lfloor \frac{n}{b} \rfloor - (b - 1)$，即刨去 $b$ 的倍数和小于 $b$ 的数。问题转化为求 $\sum_{b = 1}^n n - \lfloor \frac{n}{b} \rfloor - (b - 1)$。使用整除分块，由于 $n - \lfloor \frac{n}{b} \rfloor + 1$ 不变，每一块内是等差数列的经典形式。因此我们可以在 $O(\sqrt n)$ 的时间复杂度内解决本问题。

## 代码

```cpp
#include "alfred/all"
#include "alfred/debug"
using namespace std;
inline void optimizeIO(void) {
    ios::sync_with_stdio(false);
    cin.tie(NULL), cout.tie(NULL);
}
int main(int argc, char const *argv[]) {
    i64 n;
    optimizeIO(), cin >> n;
    m998 ans = 0, i2 = m998(2).inv(); // 预处理 2 的逆元
    for (i64 l = 1, r; l <= n; l = r + 1) {
        r = min(n / (n / l), n);
        i64 c = n - n / l + 1;
        i64 L = c - r, R = c - l;
        ans += m998(L + R) * (r - l + 1) * i2;
    }
    cout << ans << endl;
    return 0;
}

```

---

### 题解 6：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：orson111（UID 737833）
- 发布时间：2025-07-13 08:09
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/omuhei1b

# Count A%B=C

## 题目大意

给定一个 $n$，求有多少三元组 $(a,b,c)$ 满足：

1. $1 \leq a,b,c \leq n$

2. $a \neq b$，$b \neq c$，$c \neq a$

3. $a \mod b=c$

## 解

我们考虑单独一个 $x$，有多少三元组的 $b$ 是 $x$。

首先，$c<x$，这是一定的，因为 $c$ 是 $a$ 模 $x$ 的余数。

但是，$a$ 不能小于 $x$，要不然 $a$ 就等于 $c$。

而且，$c$ 不能是 $0$，既 $b \nmid c$。

所以对于单独一个 $x$，有 $n-x+1-\lfloor \frac{n}{x} \rfloor$ 个三元组满足它的 $b$ 是 $x$。

前面 $n-x+1$ 好算，用等差数列求和，后面部分是整除分块经典题。

## Code

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll MOD=998244353;
ll n,ans;
int main(){
    cin>>n;
    ans=(n%MOD)*((n+1)%MOD)%MOD*((MOD+1)/2)%MOD;
    for(ll l=1,r=1;l<=n;l=r+1){
        r=n/(n/l);
        (ans+=MOD-((r-l+1)%MOD)*((n/l)%MOD)%MOD)%=MOD;
    }
    cout<<ans<<endl;
    return 0;
}
```

---

### 题解 7：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：Trent900（UID 1145280）
- 发布时间：2026-01-16 13:09
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/vusoxeoj

这里提供一种直观的图像思路。

首先推一下式子，就可以发现其实答案就是 $a$，$b$ 选取的方案数减去 $c$ 为 $0$ 的情况数。

那么 $c$ 为 $0$ 的情况数如何计算？
- $b=2$，个数为 $\frac{n}{2}-1$。
- $b=3$，个数为 $\frac{n}{3}-1$。
- $b=4$，个数为 $\frac{n}{4}-1$。

不难发现，我们只需要快速求出 $\sum_{i=1}^n\frac{n}{i}$。接下来我们画一个图。

![](https://cdn.luogu.com.cn/upload/image_hosting/r28bnhtr.png)

以 $n=4$ 为例，要求的就是封闭图形的整点个数（包括边界）。

很快就可以发现这个图形可以被 $y=x$ 分成对称的两部分。于是只需要计算其中一部分的点数（不包括 $y=x$ 上的点），再乘 $2$，最后加上 $y=x$ 上的点数即可。

由图可知，式子就是 $\lfloor\sqrt{n}\rfloor+2\sum_{i=1}^{\lfloor\sqrt{n}\rfloor}(\lfloor\frac{n}{i}\rfloor-i)$。

发现这个式子的计算是 $\sqrt{n}$ 的，搞定。

---

### 题解 8：AT_abc414_e [ABC414E] Count A%B=C 题解

- 作者：_SLIDE_（UID 1045961）
- 发布时间：2025-07-13 09:15
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/d6dfmdaz

根据题意，答案就是
$$$
\sum_{a=1}^N\sum_{b=1}^N\sum_{c=1}^N[a\bmod b=c\wedge a,b,c\text{两两不同}]
$$$
如果 $a<b$，那么显然有 $c=a\bmod b=a$，所以枚举 $b$ 只用在 $[1,a]$ 内枚举。如果 $a\ge b$，就有 $c=a\bmod b<b\le a$。因此上式可变为
$$$
\sum_{a=1}^N\sum_{b=1}^a\sum_{c=1}^N[a\bmod b=c\wedge a\ne b]
$$$
在 $a,b$ 确定时有贡献的 $c$ 唯一，且在 $[0,b)$ 内，$[1,b)$ 又在 $[1,N]$ 内，于是上式变为
$$$
\begin{aligned}
{}&\sum_{a=1}^N\sum_{b=1}^a[a\bmod b\ne 0 \wedge a\ne b]\\
=&\sum_{a=1}^N\sum_{b=1}^a[a\bmod b\ne 0]&(a\bmod b\ne 0\Rarr a\ne b)\\
=&\sum_{a=1}^N(a-\sum_{b=1}^a[a\bmod b=0])\\
=&\sum_{a=1}^{N}a-\sum_{b=1}^N\sum_{a=b}^N[a\bmod b=0]&(\text{两个和式调换了顺序})\\
=&\sum_{a=1}^{N}a-\sum_{b=1}^N\left\lfloor\frac{N}{b}\right\rfloor&(\text{上面第三个}\sum\text{为}[1,N]\text{内 }b\text{ 的倍数个数})\\
=&\frac{N(N+1)}{2}-\sum_{b=1}^N\left\lfloor\frac{N}{b}\right\rfloor
\end{aligned}
$$$
$\sum\limits_{b=1}^N\left\lfloor\frac{N}{b}\right\rfloor$ 用整除分块求，时间复杂度 $\mathcal O(\sqrt{N})$。

代码。
```cpp
#include <iostream>
#define mod 998244353
using namespace std;
long long n,ans;
int main() {
	cin.tie(nullptr)->sync_with_stdio(false);
	cin>>n;
	if(n&1) ans=(n%mod)*((n+1)/2%mod)%mod; // n为奇数
	else ans=(n/2%mod)*((n+1)%mod)%mod; // n为偶数
	for(long long r,l=1;l<=n;l=r+1) {
		r=min(n/(n/l),n); // l~r中的数整除n都相等
		ans=(ans-n/l*(r-l+1)%mod+mod)%mod; // 共有r-l+1个数
	}
	cout<<ans<<'\n';
	return 0;
}
```
记得要取模！

---

### 题解 9：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：RainRecall（UID 761125）
- 发布时间：2025-07-13 18:33
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/p2x4ohj6

拿到题一看说求 $(a,b,c)$ 的个数，一想：这不是知道 $a,b$ 就知道 $c$ 了吗，那不就是求 $(a,b)$ 的个数吗？

其实不然，我们发现 $1\le c\le n$，且要求 $a,b,c$ 互不相等，于是有一些情况是不合法的：

- $a=c$：因为 $c=a\bmod b$，所以只有 $a<b$ 时 $a=c$。

- $b=c$：不可能，余数小于除数。

- $c=0$：也就是 $a\bmod b=0$，即 $a$ 是 $b$ 的倍数。

所以不合法的 $(a,b)$ 有两种，分别是 $a<b$ 和 $a\bmod b=0$。我们发现这两个是不可能同时满足的，所以可以分别计数：

- $a<b$：确定 $b$ 的情况下，$a$ 可以取 $1\sim b-1$，所以答案为 $\sum\limits_{b=1}^n(b-1)=\frac{n(n-1)}2$。

- $a\bmod b=0$：设 $d(n)$ 为 $n$ 的因子个数，答案即为 $\sum\limits_{i=1}^nd(i)$，但是 $n$ 很大，我们不能直接算，所以转换一下。我们发现 $i$ 这个因子在 $n$ 以内一共有 $\lfloor \frac{n}i \rfloor$ 个倍数，所以答案还可表示成 $\sum\limits_{i=1}^n\lfloor \frac{n}i \rfloor$。这是一个经典的整除分块形式，可以使用整除分块 $O(\sqrt n)$ 解决。

最后，总的 $(a,b)$ 数量为 $n^2$，用它减去以上两种数量的和即为答案。


```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int mod=998244353; 
int n,ans;
signed main(){
	cin>>n;ans=(__int128(n)*n-__int128(n)*(n-1)/2)%mod;
	for(int l=1,r;l<=n;l=r+1){
		r=n/(n/l);ans=(ans-n/l*(r-l+1)%mod+mod)%mod;
	}
	cout<<ans;
	return 0;
}
```

~~个人 E 题最快记录了说是。~~

---

### 题解 10：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：wenmingge（UID 782495）
- 发布时间：2025-07-13 14:11
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ate2a5oh

比赛的时候想了个数论分块的 $O(n\sqrt{n})$ 的算法于是顺着想猜了结论然后对了，现在补个过程。
## 思路
明显的，只要 $a$ 和 $b$ 确定了，$c$ 的值是唯一的。

如果 $a<b$，那么有 $a\bmod{b}=a$，即 $c=a$，不符合题意，舍去；舍去；如果 $a\ge b$，那么 $a\bmod{b}$ 并非定值，可以。

然后正难则反，考虑无解的情况，因为有 $b\le n$，故有 $0\le c<n$，只有 $c=0$ 时无解，即存在一个正整数 $k$，使得 $a=kb$，那么明显的有 $\lfloor\frac{n}{b}\rfloor$ 个无解情况。

整理得结果为 $\sum_{b=1}^n(n-b+1-\lfloor\frac{n}{b}\rfloor)=\sum_{b=1}^n(n-b+1)-\sum_{b=1}^n\lfloor\frac{n}{b}\rfloor=\sum_{b=1}^nb-\sum_{b=1}^n\lfloor\frac{n}{b}\rfloor=\frac{n(n+1)}{2}-\sum_{b=1}^n\lfloor\frac{n}{b}\rfloor$，然后数论分块 $O(\sqrt{n})$ 求出 $\sum_{b=1}^n\lfloor\frac{n}{b}\rfloor$ 即可。
## 代码
```cpp
#include<bits/stdc++.h>
#include<atcoder/all>
#define int long long
using namespace std;
using namespace atcoder;
const int mod=998244353;
int n,l,r,sum;
int mul(int a,int b)
{
	int res=0;
	a%=mod;
	while(b)
	{
		if(b&1)res=(res+a)%mod;
		a=(a+a)%mod;
		b>>=1;
	}
	return res%mod;
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n;
	for(l=1;l<=n;l=r+1)
	{
		if(n/l==0)r=n;
		else r=min(n,n/(n/l));
		sum+=mul(r-l+1,n/l);
		sum=(sum+mod)%mod;
	}
	int n_mul_np1;
	if(n%2==0)n_mul_np1=mul(n/2,n+1);
	else n_mul_np1=mul(n,(n+1)/2);
	cout<<(n_mul_np1-sum+mod)%mod;
	return 0;
}
```

---

### 题解 11：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：shuqiang（UID 685964）
- 发布时间：2025-07-13 13:55
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/hrlaycmy

### 题目大意

求满足以下条件的整数元组 $(a,b,c)$ 的个数模 $998244353$ 的结果。

- $1 \le a,b,c \le N$
- $a,b,c$ 全部不同。
- $a$ 除以 $b$ 的余数为 $c$。

### 题解

分析一下，可以得出：

- 如果 $a$ 是 $b$ 的倍数，那么 $c=0$，不符合第一个条件。
- 如果 $a<b$，那么 $a=c$，不符合第三个条件。

所以只需要用总情况减去以上两个情况即可。

$$
n^2-\frac{n(n-1)}{2}-\sum^n_{i=1} \lfloor \frac{n}{i} \rfloor
$$

如果暴力计算如上式子，那复杂度是 $O(n)$ 的，打表可以发现，对于 $i \le n$，$\lfloor \frac{n}{i} \rfloor$ 最多有 $\sqrt n$ 种数，对于每种数求出有多少个，最后求和即可。

所以时间复杂度为 $O(\sqrt n)$。


```cpp
#include<iostream>

using namespace std;
typedef long long ll;

const int mod = 998244353;

ll get(ll n){
	ll r = 1, res = 0;
	for(ll l = 1; l <= n; l = r+1){
		r = n/(n/l);
		res = (res + ((r-l+1)%mod) * (n/l%mod) % mod) % mod;
	}
	return res;
}

int main(){
	ll n, ans; cin >> n;
	ans = (n%mod)*(n%mod)%mod;
	if(n&1){
		ans = (ans - (n%mod)*((n-1)/2%mod)%mod + mod) % mod;
	}
	else{
		ans = (ans - (n/2%mod)*((n-1)%mod)%mod + mod) % mod;
	}
	ans = (ans - get(n) + mod) % mod;
	cout << ans << '\n';
    return 0;
}

```

---

### 题解 12：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：Eason_cyx（UID 741244）
- 发布时间：2025-07-13 12:20
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/836bg466

庆祝一下上分。

首先写一个 $O(n^3)$ 的简单暴力程序。

然后发现 $n=1 \sim 10$ 时的结果是 $0,0,1,2,5,7,12,16,22,28$。

此时打开 [OEIS](https://oeis.org/)，搜索一下，可以搜索到 [A161664](https://oeis.org/A161664)。

往下翻，找到 FORMULA（递推式）。第一个递推式是两个另外的数列相减。可以自己查看一下，即可得到式子为：

$$\displaystyle\sum_{i=1}^{n}i-\displaystyle\sum_{i=1}^{n}\lfloor\dfrac{n}{i}\rfloor$$

整除分块即可。时间复杂度 $O(\sqrt n)$。注意精细取模以及 `__int128`，因为 $(10^{12})^2 > 9 \times 10^{18}$。

本人代码用的是 UVA11526 题解中第一篇的写法。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int mod = 998244353;
int f(int x) {
    int y = sqrt(x), ans = 0;
    for(int i = 1;i <= y;i++)
        ans = (ans + x / i) % mod;
    int aa = (ans * 2 % mod - (y * y % mod) + mod) % mod;
    return aa;
} signed main() {
    int n; cin >> n;
    int ans = n % mod; int m = (n + 1) % mod;
    ans = (ans * m) % mod;
    ans = (ans * ((mod + 1) / 2)) % mod;
    ans = (ans - f(n) + mod) % mod;
    cout << ans << endl;
    return 0;
}
```

---

### 题解 13：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：Exscallop64_（UID 732034）
- 发布时间：2025-07-13 08:14
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/opntsckt

~我又来水 E 题题解了。~

## 题目简述

给定 $n$，求有多少三元组 $(a,b,c)$ 满足：

+ $a,b,c \in \mathbb N^{+},1 \le a,b,c \le n$

+ $a,b,c$ 两两不同。

+ $a \bmod b = c$

个数取模 $998244353$。

## 思路

先来转换题意，注意到以下几点性质。

1. $a,b$ 确定后 $c$ 是唯一的（显然吧……）。

2. $a > b$：若 $a=b$ 显然不可取，若 $a<b$ 则 $c = a \bmod b = a$，发现 $a = c$ 同样与题面矛盾。

3. $b \nmid a$：这点很重要，如果 $b \mid a$，则 $c = a \bmod b = 0$，不可取。

5. $a$ 确定后（$1 \le a \le n$）$b$ 的可能数量为 $\sum\limits_{b=1}^{a-1} [b \nmid a]=a-1-\sum\limits_{b=1}^{a-1} [b \mid a]$，就是个容斥，不用管 $c$ 的范围，此时显然有 $c \ge 1$，又因为 $c=a\bmod b$ 所以 $c < b < a \le n$。（上限为 $a - 1$ 就是 $b < a$ 的体现）

所以最终的答案即为 $\sum\limits_{a=1}^{n} a-1-\sum\limits_{b=1}^{a-1} [b \mid a]$，其实就是 $\sum\limits_{a=1}^{n} a-\sum\limits_{b=1}^{a} [b \mid a]$。（即把 $\sum$ 上限变为 $a$，允许了 $a=b$，但其实是不影响答案的，且方便后续做法，读者可自行思考）

再将这个式子变一下：

$$\begin{aligned}
\sum\limits_{a=1}^{n} a-\sum\limits_{b=1}^{a} [b \mid a] &= (\sum\limits_{a=1}^{n} a) - (\sum\limits_{a=1}^{n} \sum_{b=1}^{a} [b \mid a])\\
&= \frac{n(n+1)}{2} - (\sum\limits_{a=1}^{n} \sum_{b=1}^{a} [b \mid a])
\end{aligned}$$

左式不用管，考虑变形右式，我们不妨将 $b$ 给提出来，换枚举 $a$：

$$\begin{aligned}
\sum\limits_{a=1}^{n} \sum_{b=1}^{a} [b \mid a] &= \sum\limits_{b=1}^{n} \sum\limits_{a=1}^{n} [b \mid a]
\end{aligned}$$

诶，$\sum\limits_{a=1}^{n} [b \mid a]$ 不就是 $1\sim n$ 中 $b$ 的倍数数量吗，~根据我们小学就学过的~，$\sum\limits_{a=1}^{n} [b \mid a] = \lfloor \frac{n}{b} \rfloor$。

因此答案即为 $\frac{n(n+1)}{2} - (\sum\limits_{b=1}^{n} \lfloor \frac{n}{b} \rfloor)$，这右边不显然是个数论（整除）分块模版吗，不会的自己去看[这个](https://oi-wiki.org/math/number-theory/sqrt-decomposition/)。

最后讲个笑话，这个猎奇作者赛时可能没看到这句话：

> Find the number, modulo 
$998244353$。

傻傻敲了个 `__int128`，然后……

## 复杂度分析

+ 时间复杂度：仅有个数论分块，$O(\sqrt{n})$，比赛时遇到 $n \le 10^{12}$ 要敏锐地想到根号复杂度。

+  空间复杂度：无任何数组，$O(1)$。

```cpp
#include<bits/stdc++.h>

using namespace std;
using ll = long long;

const int MOD = 998244353;//一定不要像这个猎奇作者一样哦

ll n;
int ans;

int Power(int x, int y){//快速幂
  int res = 1;
  for(; y; y >>= 1, x = 1ll * x * x % MOD){
    if(y & 1) res = 1ll * x * res % MOD;
  }
  return res;
}

int main(){
  cin >> n;
  for(ll l = 1, r; l <= n; l = r + 1){
    r = n / (n / l);
    (ans += 1ll * ((r - l + 1) % MOD) * ((n / l) % MOD) % MOD) %= MOD;
  }
  n %= MOD;//一定要先取模一下，不然炸 long long
  cout << (1ll * n * (n + 1) % MOD * Power(2, MOD - 2) % MOD - ans + MOD) % MOD;//注意不能直接除以 2，要乘上它的逆元！
  return 0;
}
``````

---

### 题解 14：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：NoctMote（UID 948249）
- 发布时间：2026-11-26 19:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/508hz6tx

先考虑转换题面中的要求，第一个和第三个不用转换，考虑转换第二个。

首先有 $c=a\bmod b$。

那么 $a,b,c$ 满足一三条件却出现重复当且仅当：

- $b > a$，这样子会有 $c=a$

所以需要满足 $a > b$，而且还需要满足 $a$ 不是 $b$ 的倍数，否则会有 $c=0$。

那么转换题意为求：

$$
\sum_{a=1}^{n}\sum_{b=1}^{a-1}[a \bmod b \ne 0]
$$

这个东西不是很好统计，考虑正难则反，变成统计 $a$ 有多少个倍数是 $\le n$ 的，这显然是有 $\left \lfloor \frac{n}{a} \right \rfloor$ 个，题目变成：

$$
\binom{n}{2} - \sum_{a=1}^{n} \left \lfloor \frac{n}{a} \right \rfloor
$$

后面这个可以用整除分块做。时间复杂度是 $O(\sqrt{n})$ 的。

这道题目一定要注意取模，不然 $n \le 10^{12}$ 很容易爆 `long long`。

:::success[Code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int mod=998244353;
int n;
int qpow(int x,int y){
    int ans=1;
    while(y){
        if(y&1)ans=ans*x%mod;
        x=x*x%mod;y>>=1;
    }
    return ans;
}
void update(int &x,int y){x=((x+y%mod)%mod+mod)%mod;return;}
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0);cout.tie(0);
    cin>>n;
    int ans=n%mod*((n+1)%mod)%mod*499122177%mod;
    for(int l=1,r=0;l<=n;l=r+1){
        r=n/(n/l);
        update(ans,-(r-l+1)%mod*(n/l));
    }
    cout<<ans;
    return 0;
}
```
:::

---

### 题解 15：AT_abc414_e

- 作者：jojo222（UID 1046434）
- 发布时间：2025-07-13 18:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vkw106el

首先要用到第一个条件，可以得到 $a\nmid b$，不然 $c=0$。

接着从第三个条件中，可以证明 $c$ 是唯一的（$c=a\bmod b$）。

然后要用到第二个条件。
1. $a<b$，$c=a$，不符合。
2. $a=b$，虽然不符合，但是也不符合 $a\nmid b$，不用排除。

所以 $a>b$。

综上，$a\nmid b$ 且 $a<b$，答案等于 $\frac {N(N+1)}2-\lfloor\frac N1\rfloor-\lfloor\frac N2\rfloor-\cdots-\lfloor\frac NN\rfloor$。

因为计算这个公式是 $O(N)$ 的，考虑优化。
$$\begin{cases}\lfloor\frac Ni\rfloor=x&(i\le\sqrt N)\\\lfloor\frac Nx\rfloor=i&(x>\sqrt N)\end{cases}$$
设 $f(i)$ 为满足 $\lfloor\frac Nx\rfloor=i$ 时 $x$ 的个数，这时后半部分的和为
$$\sum_{i=1}^{\lfloor\sqrt N\rfloor}\lfloor\frac Ni\rfloor+\sum_{i=1}^{\lfloor\sqrt N\rfloor}f(i)\times i$$
但是当 $\lfloor\frac N i\rfloor=i$ 时两个式子重复算了，这时正确答案为 $i$，要减去所有符合条件的 $i$。

继续推算，在 $\lfloor\frac Nx\rfloor=i$ 时我们喜提了一个不等式：
$$\begin{cases}x\times i\le N\\x\times(i+1)>N\end{cases}$$
简化得
$$\begin{cases}x\le\lfloor\frac Ni\rfloor\\x\ge\lceil\frac{N+1}{i+1}\rceil\end{cases}$$
这时
$$\begin{aligned}f(i)&=\lfloor\frac Ni\rfloor-\lceil\frac{N+1}{i+1}\rceil+1\\&=\lfloor\frac Ni\rfloor-\lfloor\frac{N+i+1}{i+1}\rfloor+1\\&=\lfloor\frac Ni\rfloor-\lfloor\frac{N}{i+1}\rfloor\end{aligned}$$
带入计算即可。

呼，讲完了，建议评绿。[代码](https://atcoder.jp/contests/abc414/submissions/67570370)。

---

### 题解 16：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：Lawrenceling（UID 1026751）
- 发布时间：2025-07-13 17:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9t0dgyhf

## 前言 
群模乱舞了属于是，赛时不会取模含恨离场了。

我的[~死亡回放~](https://www.luogu.com.cn/paste/h3lj9mdh)。

## 题意
请计算满足以下条件的有序整数三元组 $(a,b,c)$ 的个数，并将结果对 $998244353$ 取模。

- $1\le a,b,c\le n$
- $a\ne b\ne c$
- $a \bmod b=c$


## 解法
根据样例解释，我们观察到一个性质：只需要 $a \bmod b \ne 0$，那么总是存在一个 $c$ 构成一个合法三元组。

考虑正难则反，用总的个数减去不合法的个数，所有上述的三元组个数显然为 $\frac{n(n+1)}{2}$，思考得不合法个数为 $1$ 至 $n$ 每个数的因子个数，即：

$$\sum_{i=1}^{n} \lfloor \frac{n}{i} \rfloor$$

上述是一个经典 Trick，用数论分块一下就搞完了，时间复杂度 $O(\sqrt n)$。

注意取模的时候要每做一次运算就取模，而且注意负数取模的情况，我已经吃过很多取模的亏了呜呜呜。

## AC CODE

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int MOD=998244353;
inline int m(int x){return (x%MOD+MOD)%MOD;}
signed main()
{
	int n,ans=0,sum,r;
	cin>>n;
	ans=m(n+1)*m(n)/2%MOD;
	for(int l=1;l<=n;l=r+1)
	{
		r=n/(n/l);
		sum=m(n/l)*m(r-l+1)%MOD;
		ans-=sum;
		ans=m(ans);
	}
	ans=m(ans);
	cout<<ans;
	return 0;
} 
```

---

### 题解 17：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：zyn0309（UID 864310）
- 发布时间：2025-07-13 14:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rvr6rz2a

[题目传送门](https://atcoder.jp/contests/abc414/tasks/abc414_e)

### 思路
容易发现，对于固定的 $a$ 和 $b$，$c$ 都是固定的。如果 $a < b$，$a$ 和 $c$ 肯定相等，所以只需要考虑 $a \ge b$ 的情况。这时因为 $1 \le a, b, c \le N$，即对于所有 $1 \le b \le a \le N$ 且 $b$ 不是 $a$ 的因数的点对计数，答案即为点对总数减去所有数因数个数和，把因数个数和换为倍数个数和，得出答案为：

$$
\frac{N \times (N+1)}{2}+\sum_{i=1}^{N} \lfloor \frac{N} {i} \rfloor
$$

右边那个求和直接数论分块即可。

### Code

```cpp
#include<bits/stdc++.h>
#define int __int128 
using namespace std;
namespace fast_IO {
#define IOSIZE 100000
	char ibuf[IOSIZE], obuf[IOSIZE], *p1 = ibuf, *p2 = ibuf, *p3 = obuf;
#define getchar() ((p1==p2)and(p2=(p1=ibuf)+fread(ibuf,1,IOSIZE,stdin),p1==p2)?(EOF):(*p1++))
#define putchar(x) ((p3==obuf+IOSIZE)&&(fwrite(obuf,p3-obuf,1,stdout),p3=obuf),*p3++=x)
#define isdigit(ch) (ch>47&&ch<58)
#define isspace(ch) (ch<33)
	template<typename T> inline T read() { T s = 0; int w = 1; char ch; while (ch = getchar(), !isdigit(ch) and (ch != EOF)) if (ch == '-') w = -1; if (ch == EOF) return false; while (isdigit(ch)) s = s * 10 + ch - 48, ch = getchar(); return s * w; }
	template<typename T> inline bool read(T &s) { s = 0; int w = 1; char ch; while (ch = getchar(), !isdigit(ch) and (ch != EOF)) if (ch == '-') w = -1; if (ch == EOF) return false; while (isdigit(ch)) s = s * 10 + ch - 48, ch = getchar(); return s *= w, true; }
	template<typename T> inline void print(T x) { if (x < 0) putchar('-'), x = -x; if (x > 9) print(x / 10); putchar(x % 10 + 48); }
	inline bool read(char &s) { while (s = getchar(), isspace(s)); return true; }
	inline bool read(char *s) { char ch; while (ch = getchar(), isspace(ch)); if (ch == EOF) return false; while (!isspace(ch)) *s++ = ch, ch = getchar(); *s = '\000'; return true; }
	inline void print(char x) { putchar(x); }
	inline void print(char *x) { while (*x) putchar(*x++); }
	inline void print(const char *x) { for (int i = 0; x[i]; i++) putchar(x[i]); }
	inline bool read(std::string& s) { s = ""; char ch; while (ch = getchar(), isspace(ch)); if (ch == EOF) return false; while (!isspace(ch)) s += ch, ch = getchar(); return true; }
	inline void print(std::string x) { for (int i = 0, n = x.size(); i < n; i++) putchar(x[i]); }
	inline bool read(bool &b) { char ch; while(ch=getchar(), isspace(ch)); b=ch^48; return true; }
	inline void print(bool b) { putchar(b+48); }
	template<typename T, typename... T1> inline int read(T& a, T1&... other) { return read(a) + read(other...); }
	template<typename T, typename... T1> inline void print(T a, T1... other) { print(a), print(other...); }
	struct Fast_IO { ~Fast_IO() { fwrite(obuf, p3 - obuf, 1, stdout); } } io;
	template<typename T> Fast_IO& operator >> (Fast_IO &io, T &b) { return read(b), io; }
	template<typename T> Fast_IO& operator << (Fast_IO &io, T b) { return print(b), io; }
#define cout io
#define cin io
} using namespace fast_IO;
const int N=1e6+10,mod=998244353;
int n,ans;
signed main(){
	cout>>n;
	ans=n*(n+1)/2;
	for(int l=1;l<=n;++l){
	  int r=n/(n/l);
	  ans-=(r-l+1)*(n/l);
	  l=r;
	}
	cout<<ans%mod<<"\n";
	return 0;
}
```

---

### 题解 18：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：xiaoyin2011（UID 377258）
- 发布时间：2025-07-12 22:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mc03ra55

## AT_abc414_e [ABC414E] 数 `A%B=C` 题解

[题目链接](https://www.luogu.com.cn/problem/AT_abc414_e)

### 题目大意

给出 $N$，求互不相同的正整数三元组 $(a, b, c)$ 的个数。其中 $1 \le a, b, c \le N$，且 $a \bmod b = c$。

根据样例，发现 $a \ne c$（即 $\lfloor \frac{a}{b} \rfloor \ne 0$）。

### 思路及实现

显然，如果确定 $c$，那么 $b > c$，否则不会构成余数。$a$ 可以表示为含有正整数 $k$ 的式子 $a = k \times b + c$。同时 $a \le N$，故 $k$ 取值范围 $[1, \lfloor \frac{N-c}{b} \rfloor]$。故固定 $b,c$，有 $\lfloor \frac{N-c}{b} \rfloor$ 个 $a$。

那么结果是：

$$S = \sum_{b=2}^{N} \sum_{c=1}^{b-1} \lfloor \frac{N-c}{b} \rfloor$$

假设 $T(b) = \sum_{c=1}^{b-1} \lfloor \frac{N-c}{b} \rfloor$。其可以变形为 $\sum_{x=N-b+1}^{N-1} \lfloor \frac{x}{b} \rfloor$。

假设 $N = y \times b + r$，$0 \le r < b$。下界 $N-b+1=y\times b + r - b + 1 = (y-1)\times b + (r + 1)$，上界 $N-1=y\times b +r - 1 = y\times b + (r-1)$。

从而界被分成两部分：

- $[(y-1) \times b + (r + 1), (y-1) \times b + (b - 1)]$，商为 $y-1$，个数是 $b-1-r-1+1=b-r-1$，和为 $(y-1)\times(b-r-1)$。

- $[y\times b,y\times b + (r - 1)]$，商为 $y$，个数是 $r$，和为 $y\times r$。

从而整个界总和 $(y-1)\times(b-r-1)+y\times r=(y-1)\times(b-r-1)+(y-1)\times r+r=(y-1)\times(b-1)+r$。

现在，$T(b) = \sum_{x=N-b+1}^{N-1} \lfloor \frac{x}{b} \rfloor = (y-1)(b-1)+r$，$N=y\times b + r$。

又可以得到 $(y-1)(b-1)+r=yb-y-b+1+r=N-y-b+1=N-y+(b-1)$。

带回得到 $T(b) = N - \lfloor \frac{N}{b} \rfloor + (b-1)$。

最后，$S=\sum_{b=2}^{N} [N - \lfloor \frac{N}{b} \rfloor + (b-1)] = \sum_{b=2}^{N} N - \sum_{b=2}^{N} \lfloor\frac{N}{b}\rfloor + \sum_{d=1}^{N-1} d=(N-2+1)\times N - \sum_{b=2}^{N} \lfloor\frac{N}{b}\rfloor + \frac{(1+N-1)(N-1)}{2}=\frac{N(N-1)}{2}-\sum_{b=2}^{N}\lfloor\frac{N}{b}\rfloor =\frac{N(N-1)}{2} - \sum_{b=1}^{N}\lfloor\frac{N}{b}\rfloor + \frac{N}{1}=\frac{N(N+1)}{2}-\sum_{b=1}^{N}\lfloor\frac{N}{b}\rfloor$。

$$S = \frac{N(N+1)}{2}-\sum_{b=1}^{N}\lfloor\frac{N}{b}\rfloor$$

可以先计算 $\frac{N(N+1)}{2}$。

对于 $\sum_{b=1}^{N}\lfloor\frac{N}{b}\rfloor$ 则非常规范化，可以使用数论分块（整除分块）在 $O(\sqrt N)$ 下解决。

---

这是一道[整除分块](https://www.luogu.com.cn/problem/P2261)的题目。

简单来讲不是枚举 $i$ 以求得 $\lfloor\frac{N}{i}\rfloor$，而是断成几个 $i$ 能够得到同样的结果 $\lfloor\frac{N}{i}\rfloor$。这种方法总能在 $i$ 和 $\lfloor\frac{N}{i}\rfloor$ 中选择少者枚举，从而保证复杂度。

本题中可以如下解决：

```cpp
for (ll l = 1, r; l <= N; l = r + 1) // l = r + 1，前往下一块区域
{
    r = N / (N / l); // r 是最大的能让 floor(N / r) = floor(N / l) 的 r，所以在区间 [l, r] 内，值都是 floor(N / l)
    res += (r - l + 1) * (N / l); // 贡献是个数乘以单个
}
```

---

题目要求统计后答案对 $998244353$，在题目各处添加取模即可。此外，相减时注意先加上取模值再取模得到正数，最开始有一个计算 $\frac{N(N+1)}{2}$，可以预计算 $2$ 的逆元，因为只有常量，所以提前算好写在程序里也行。

### AC Code

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll mod = 998244353;
const ll inv2 = 499122177;
ll N, tc, sc = 0;
int main() 
{
    scanf("%lld", &N);
    tc = ((N % mod) * ((N + 1) % mod) % mod) * inv2 % mod;
    for (ll l = 1, r; l <= N; l = r + 1)
	{
        r = N / (N / l);
        ll t = ((N / l) % mod) * ((r - l + 1) % mod) % mod;
        sc += t;
        sc %= mod;
    }
    printf("%lld\n", (tc - sc + mod) % mod);
    return 0;
}
```

---

### 题解 19：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：fush（UID 755820）
- 发布时间：2025-07-13 10:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/b1fx0jcn

题目要求 $1 \le c$，说明 $b \nmid a$。  
由于 $c$ 必定小于 $b$，只用保证 $1 \le b \le a \le N$ 即可。

考虑求解。  
我们要求 $\sum_{i=1}^n \varphi(i)$，但是 $n$ 过大，线性筛无法胜任。

我们换种方法，在没有第一条的情况下，我们等差数列求和一下即可，$ans = \frac{n(n+1)}{2}$。   
我们想想加上第一条时，$ans$ 要减去多少。    
我们把求因子个数转换一下，变成**每个数的倍数个数**，即 $\sum_{i=1}^n {\left\lfloor\dfrac{n}{i}\right\rfloor}$，这个式子用整除分块即可。

赛时代码：
```c++
#include<bits/stdc++.h>
using namespace std;
#define endl '\n'
#define FL(a,b,c) for(int a=(b),a##end=(c);a<=a##end;++a)
#define FR(a,b,c) for(int a=(b),a##end=(c);a>=a##end;--a)
#define lowbit(x) ((x)&-(x))
#define eb emplace_back
#define SZ(x) (int)((x).size())
#define int long long
#define vt vector
#define fr first
#define se second
#define ar(x) array<int,x>
#define PII pair<int, int>
#define max(a, b)({auto f7r=(a);auto j3h=(b);f7r<j3h?j3h:f7r;})
#define cmax(a, b)({auto j3h=(b);(j3h>a)&&(a=j3h);})
#define min(a, b)({auto f7r=(a);auto j3h=(b);f7r>j3h?j3h:f7r;})
#define cmin(a, b)({auto j3h=(b);(j3h<a)&&(a=j3h);})
constexpr int N = 1e6 + 10, mod = 998244353;
int32_t main(){
    cin.tie(0)->sync_with_stdio(0);
    int n;
    cin >> n; 
    int m = (n) % mod, s = 0;
    int ans = m * (m + 1) % mod * 499122177 % mod;
    for (int l = 1, r; l <= n; l = r + 1) {
        r = n / (n / l);
        s += (r - l + 1) % mod * ((n / l) % mod) % mod;
        s %= mod;
    }
    cout << (ans - s + mod) % mod<< "\n";
    return 0;
}
```

---

### 题解 20：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：mysterys（UID 659165）
- 发布时间：2025-07-13 10:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3bdl48id

简单题。
# 思路
考虑枚举 $a$，理论上应该有 $a$ 个增量。但是由于 $c \ge 1$，所以要减去 $a$ 的因子个数。

求 $1\sim n$ 的因子个数和是整除分块的一个经典运用，然后就做完了。
# Code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define FILE(x) freopen(x".in","r",stdin);freopen(x".out","w",stdout);
#define int long long
const int mod=998244353;
int n,ans;
inline int qpow(int a,int b){
    int res=1;
    while(b){
        if(b&1) res=res*a%mod;
        a=a*a%mod; b>>=1;
    }
    return res;
}
signed main(){
    cin.tie(nullptr)->sync_with_stdio(false);
    cin>>n; int m=n;
    n%=mod; ans=n*(n+1)%mod*qpow(2,mod-2)%mod;
    for(int l=1,r;l<=m;l=r+1){
        r=m/(m/l); 
        int val=(r-l+1)*(m/l)%mod;
        ans=((ans-val)%mod+mod)%mod;
    }
    cout<<ans;
    return 0;
}
```

---

### 题解 21：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：zyk_mod998244353（UID 962682）
- 发布时间：2025-07-13 08:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/s3unxgz7

# 前置知识

数学；整除分块。

# 题意理解

我们需要统计 $a \bmod b=c$ 的三元组 $(a,b,c)$ 的数量，且保证 $a \neq b \neq c$ 且 $a,b,c$ 是正整数。

# 解题思路

我们知道，对于固定的 $a,b$，$c$ 的值是一定的。所以，我们只需要保证 $a \neq c,b \neq c,a \neq b$ 之后，枚举 $a,b$ 两个数就行了。

接着，我们运用小学知识，能够得到，余数小于除数，也就是 $c<b$。这就意味着 $c \neq b$ 是必然的。所以我们只需要保证 $a \neq b,a \neq c$ 就够了。

我们接着考虑，如果 $a<b$，那么一定有 $a=c$，所以 $a \geq b$。而当 $a=b$ 的时候，$c=a \bmod b=0$，不是正整数，故得到 $a>b$。

而当 $b=1$ 的时候，$c=0$，舍；$b=n$ 时候，$a$ 没有取值，舍。所以 $b$ 的取值范围是 $[2,n-1]$ 中的所有正整数。所以我们只需要枚举 $b$，再统计 $a$ 的数量即可。

对于某一个固定的 $b$，我们约定 $a$ 的取值数量为 $f(a)$，有以下式子成立（可以自己推理一下）：
$$
f(a)=n-b+1-\lfloor \cfrac{n}{b} \rfloor
$$
其中，$n-b+1$ 是可以用 $O(1)$ 的数学公式计算，推理得到为 $\cfrac{(n+1)(n-2)}{2}$。而 $\lfloor \cfrac{n}{b} \rfloor$ 是最经典的**整除分块**！代码就非常好写了，注意取模和除法的逆元（我是用快速幂处理的）。

Code:
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const ll MOD=998244353;
ll n,ans,res;
inline ll qpow(ll a,ll b){
	ll res=1;
	while(b){
		if(b&1) res=res*a%MOD;
		a=a*a%MOD;
		b>>=1;
	}
	return res;
}
int main(){
	cin>>n;
	ans=(n+1)%MOD*((n-2)%MOD)%MOD;
	ans=ans*qpow(2,MOD-2)%MOD;
	for(ll i=1,j;i<=n;i=j+1){
		j=n/(n/i);
		res=(n/i*(j-i+1)%MOD+res)%MOD;
	}
	res-=n+1;
	cout<<((ans-res%MOD)%MOD+MOD)%MOD;
	return 0;
}
```

---

### 题解 22：AT_abc414_e 题解

- 作者：Melo.VVちゃん（UID 750292）
- 发布时间：2025-07-13 08:36
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/t4jyngcm

简单题。

注意到三元组中的三个数两两不同，等价于 $a>b>c$，考虑枚举一个 $b$，又发现当 $a$，$b$ 确定的时候，$c$ 也随之确定，所以题目转化为对于每个可行的 $b$，求出所有大于他的，且不是他的倍数的 $a$（因为 $c>0$）。

然后基本就做完了，大于 $b$ 的数一共 $N-b$ 个，其中 $b$ 的倍数有 $\lfloor\frac{N}{b}\rfloor$ 个，删去 $b$ 本身，那么合法的 $a$ 一共 $N-b-\lfloor\frac{N}{b}\rfloor+1$ 个。

求 $\sum_{b=2}^{N-1}N-b-\lfloor\frac{N}{b}\rfloor+1$，对 $b$ 进行整除分块操作，剩下的部分用小学数学知识就做完了。

复杂度 $\Theta(\sqrt{N})$。

注意在做乘法的时候可能会爆。

code

```cpp
#include <bits/stdc++.h>
#define int __int128
#define f(i ,m ,n ,x) for (int i = (m) ; i <= (n) ; i += (x))

template < typename T > inline void read ( T &x ) {
	x = 0 ;
	bool flag (0) ; char ch = getchar () ;
	while (! isdigit (ch)) {
		flag = ch == '-' ;
		ch = getchar () ;
	} while (isdigit (ch)) {
		x = (x << 1) + (x << 3) + (ch ^ 48) ;
		ch = getchar () ;
	} flag ? x = - x : 0 ;
} template < typename T ,typename ...Args >
inline void read ( T &x ,Args &...tmp) {
	read (x) ,read (tmp...) ;
}

const int mod = 998244353ll ,ni = 499122177ll ;
//ni 是 2 在模 mod 意义下的逆元，用于一会的等差数列求和
int n ,ans ;

inline void add (int &x) {
	while (x < 0) x += mod ;
}

template < typename T > inline void print ( T x ) {
	if (x >= 10) print (x / 10) ;
	putchar (x % 10 + '0') ;
}

signed main () {
	read (n) ;
	for (int i = 2 ,r ; i <= n - 1 ; i = r + 1) {
		r = n / (n / i) ;
		int len = (r % mod - (i % mod) + 1) % mod ;
		add (len) ;
		(ans += n * len % mod) %= mod ;
		(ans -= (r + i) % mod * len % mod * ni % mod) ;
		add (ans) ;
		ans -= len * (n / r) % mod ;
		add (ans) ;
		(ans += len) %= mod ;
	} print (ans) ;
	return 0 ;
}
```

---

### 题解 23：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：AKCoder（UID 1753377）
- 发布时间：2026-10-25 21:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/g6eyxtos

我们进行容斥，把题目转化成，无限制减去取模之后为 $0$ 的个数。

无限制显然就是对于所有的 $i\le n$，都有 $S_i=i$，$S$ 代表当前的方案数。

求和一下就是无限制的总数，即：

$$
\begin{aligned}
\sum_{i=1}^nS_i &= \sum_{i=1}^n i \\
&= \dfrac{n(n+1)}{2}
\end{aligned}
$$

---

若当前数为 $n$，取模之后等于 $0$ 的情况其实就是 $\lfloor\dfrac ni \rfloor$，求和之后就是：

$$
\sum_{i=1}^n \lfloor\dfrac ni \rfloor
$$

显然可以整除分块。

---

因为 $\lfloor\dfrac ni \rfloor$ 有一个很美好的性质，就是有很多东西是相同的。

所以我们把相同分作一个块来统计。

首先 $k = \lfloor\dfrac ni \rfloor$，有 $\dfrac{n}{k}$ 个，下一个左端点可以从这一次的右端点得来。



::::success[整除分块 code]
```cpp
ll calc(ll n) {
    ll ans = 0;
    for (ll l = 1, r = 0; l <= n; l = r + 1) {
        ll k = n / l;
        r = n / k;
        (ans += (ll)(r - l + 1) * k) %= P;
    }
    return ans;
}
```
::::

---



::::success[code && [submission](https://atcoder.jp/contests/abc414/submissions/80390755)]
```cpp
#include <bits/stdc++.h>

using namespace std;
#define ll long long

const int P = 998244353;

ll calc(ll n) {
    ll ans = 0;
    for (ll l = 1, r = 0; l <= n; l = r + 1) {
        ll k = n / l;
        r = n / k;
        (ans += (ll)(r - l + 1) * k) %= P;
    }
    return ans;
}

ll n;

int main() {
    scanf("%lld", &n);
    __int128 ans = (((__int128)n * (n + 1) % P * ((P + 1) / 2)) % P - calc(n) % P) % P;
    printf("%lld\n", (ll)(ans + P) % P);
    return 0;
}
```
::::

---

### 题解 24：AT_abc414_e

- 作者：Modest_xi（UID 717476）
- 发布时间：2026-03-28 12:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6w4xn6u8

## 做法
首先 $N\ge a>b>c\ge 1$ 是显然的。

其次 $a,b$ 已知 $c$ 就确定了。且只需要保证 $a>b$ 那么 $c$ 就一定满足 $c\ne a,c\ne b$。

然后正难则反统计在 $b$ 已确定的情况下**不合法**的 $a$ 的数量。答案就是 $\binom{n}{2}-\sum_{b=1}^{N}\lfloor\frac{N}{b} \rfloor$。

以 $b$ 为除数的情况下，$[1,N]$ 里面有 $\lfloor\frac{N}{b} \rfloor$ 个 $a$ 满足 $a>b$ 且 $a$ 是 $b$ 的倍数，此时 $c=0$ 不合法。

考虑如何计算 $\sum_{b=1}^{N}\lfloor\frac{N}{b} \rfloor$。

整除分块即可。

::::success[Accepted code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int mod=998244353;
int n,ans=0,l,r;
signed main()
{
    ios::sync_with_stdio(0);
    cout.tie(0);
    cin.tie(0);
    cin>>n;
    for(l=1;l<=n;l=r+1)
	{
		r=n/(n/l);
		ans+=(r-l+1)*(n/r);	
	}
	if(n%2==0)cout<<(((n/2)%mod)*((n+1)%mod)-ans)%mod;
	else cout<<((((n+1)/2)%mod)*((n)%mod)-ans)%mod;
	return 0;
}
```
::::

---

### 题解 25：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：bz029（UID 891152）
- 发布时间：2025-07-13 09:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2hoaunun

### 解题思路
由于余数 $c$ 于 $a,b$ 密切相关，且当 $a,b$ 一定时，$c$ 是唯一的，确定的。因此在统计答案是不需要枚举 $c$。
为了防止数对重复，我们规定：$a>b>c$。

再由题面知，$1\le c$，即 $c$ 不能为 $0$，也就是 $a$ 不能是 $b$ 的倍数的情况都成立。所以我们只要知道 $(a,b)$（$b\le a$）的所有可能对数 $sum$ 和 $(a,b)$ 中 $b\mid a$（$b$ 能整除 $a$，$b\le a$）的对数 $ans$。最终答案就是 $sum-ans$。

解释一下上面为什么 $a$ 可以与 $b$ 相等：是因为当 $a=b$ 时，$b\mid a$ 成立所以它在 $sum$ 和 $ans$ 里都统计了一次，在最终答案里抵消了相当于没统计，所以上面的 $a$ 可以与 $b$ 相等。

$sum$ 的计算十分简单，因为在 $a=i$ 时有 $i$ 个数对，所以 $sum=1+2+3+\cdots+N-1+N=\dfrac{(1+N)\times N}{2}$。 时间复杂度 $O(1)$。

但是 $ans$ 就比较难在 1s 计算了，它的计算需要使用“数论分块”算法。在此，我就不~~献丑~~介绍了。不会的同学可以学习 [P3935 Calculating](https://www.luogu.com.cn/problem/P3935) 及其[题解](https://www.luogu.com.cn/problem/solution/P3935)，它告诉了我们，如何在 $\sqrt{N}$ 的时间里求出 $1$ 到 $N$ 内的约数个数和。

代码如下：

```cpp
for(int l=1,r;l<=N;l=r+1){
    r=N/(N/l);
    ans+=(N/r)%mod*((r-l+1)%mod)%mod;
    ans%=mod;
}
```
最后只要注意取模并统计答案就行了。

时间复杂度：$O(\sqrt{N})$。

### 赛时代码
代码很短，不含注释只有 300 多 Byte。
```cpp
#include<bits/stdc++.h>
#define int long long//记得开long long
using namespace std;
const int mod=998244353;//记得取模

int N,ans;

signed main(){
	cin>>N;
	for(int l=1,r;l<=N;l=r+1){//统计约数对数
		r=N/(N/l);
		ans+=(N/r)%mod*((r-l+1)%mod)%mod;
		ans%=mod;
	}
	int sum;//统计所有可能对数
	if(N%2) sum=(N+1)/2%mod*(N%mod)%mod;
	else sum=N/2%mod*((N+1)%mod)%mod;
	cout<<(sum-ans+mod)%mod;//输出答案
	
	return 0;
}
```

---

### 题解 26：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：high_sky（UID 701202）
- 发布时间：2025-07-13 09:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8fcg3lwi

## 题目大意
求有多少组 $(a,b,c)$ 使得满足：
- $1\leq a,b,c\leq n$。
- $a\equiv c \pmod{b}$。
- $a,b,c$ 为两两不同的正整数。

## 思路
注意到移项过后：
$$
b\mid(a-c)
$$

首先考虑枚举 $b$，然后算答案。

注意到 $c$ 是模 $b$ 过后产生的结果。故满足：$1\leq c< b$，即 $1\leq c\leq b-1$。

考虑枚举 $p=kb$，其中 $k$ 是正整数，且 $p\leq n$。考虑怎么算答案。

根据上述我们有以下的式子：
$$
\left\{\begin{matrix}
a-c=kb=p \\
1\leq c\leq b-1 \\
a\leq n
\end{matrix}\right.
$$

结合第一个和第三个式子我们可以推出来第四个式子：
$$
a=p+c\leq n\Rightarrow c\leq n-p
$$

再结合第二个式子可以得到：
$$
1\leq c\leq \min\{b-1,n-p\}
$$

那么我们得出 $c$ 的取值范围，就是当前所有的方案。

于是可以得到以下代码：
```cpp
int ans = 0;
for (int b = 2;b <= n;b ++) {
    for (int p = b;p <= n;p += b)
        ans += min(b-1,n-p);
}
```

不难发现 $b$ 不变，$p$ 一直变大，故 $n-p$ 一直变小，也就是说存在一个分界点使得前面的值全部取 $b-1$，后面的值全部取 $n-p$，当然 $p$ 是会变的。

故解这个式子：
$$
b-1\leq n-p=n-kb\Rightarrow k=\frac{n-b+1}b
$$

设 $t=\left\lfloor\frac{n}b\right\rfloor$ 表示 $k$ 的最大值，那么我们展开 $k$ 就可以得到：
$$
k=\frac{n-b+1}b=\frac{n+1}{b}-1=\frac{n}{b}-1=t-1
$$

我们需要讨论一下这个 $\frac{n+1}b$ 能不能拆。注意到 $b\geq 2$，所以说 $\frac{n+1}b$ 可以拆成 $\frac n b +\frac 1 b$，而 $\frac{1}b$ 显然是小数，舍去即可。这里主要是讨论拆开后的向下取整的值是否不变。

也就是说我们除了最后一项，其余的都是 $b-1$，换言之可以表示为：
$$
(t-1)\times(b-1)+n-\left\lfloor\frac{n}{b}\right\rfloor \times b
$$

你可以看出来后面是取模，也许可以做，但是我们这里不讨论。

换成 $t$ 可以变成：
$$
(t-1)\times(b-1)+n-t\times b\\
\Rightarrow t\times(b-1-b)+1-b+n\\
\Rightarrow n+1-b-t
$$

我们发现 $n+1-b$ 是可以直接算出来的，后面的 $-t$ 类似于 $\sum_{k=1}^n \left\lfloor\frac{n}{k}\right\rfloor$，是一个基础的整除分块题目。

然后我们就用 $\mathcal{O}(\sqrt n)$ 的做法拿下这道题目了。

## 代码
代码很短：
```cpp
#include <iostream>
#include <cstdio>
#include <stdlib.h>
#include <cstring>
#include <algorithm>
#include <vector>
#define int long long
//#define N 
using namespace std;
const int mod = 998244353;
int n;
int qpow(int a,int b) {
	int res = 1;
	while(b) {
		if (b & 1) res = res * a % mod;
		a = a * a % mod;
		b >>= 1;
	}
	return res;
}
signed main(){
	int inv2 = qpow(2,mod - 2);
	cin >> n;
	int ans = n % mod * (n % mod) % mod; 
	int res = 0;
	for (int l = 1,r;l <= n;l = r + 1) {
		r = n / (n / l);
		res += (r - l + 1) * (n / l);
		res %= mod;
	}
	ans = (ans - res + mod + n) % mod;
	ans = (ans + mod - (n % mod * (n % mod + 1) % mod * inv2 % mod)) % mod;
	cout << ans;
	return 0;
}
```

---

### 题解 27：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：stripe_python（UID 928879）
- 发布时间：2025-07-13 09:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/32fls2yc

由 $a \bmod b=c$ 且 $c \ne 0$，若 $a < b$，则 $a \bmod b=a$，不符合题意；于是有 $b \nmid a$。

正难则反，考虑计算 $b \mid a$ 的 $(a,b)$ 数目然后用总数减去。满足 $1 \le b < a \le n$ 的 $(a,b)$ 有 $\dfrac{n(n+1)}{2}$ 组，而满足 $b \mid a$ 的 $(a,b)$ 有

$$
\sum_{b=1}^{n} \lfloor \dfrac{n}{b} \rfloor
$$

组。这是一个经典结论，就是枚举 $b$，$n$ 以内 $b$ 的倍数有 $\lfloor \dfrac{n}{b} \rfloor$ 个，可以看看 [P2424 约数和](https://www.luogu.com.cn/problem/P2424)。

这个玩意一眼数论分块，不了解数论分块的可以看我的 [数论复习笔记](https://www.luogu.com.cn/article/a81pk9hb)。于是就做完了，复杂度 $O(\sqrt{n})$。

[AC Code](https://atcoder.jp/contests/abc414/submissions/67539053)。

---

### 题解 28：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：_Lerche_（UID 1448462）
- 发布时间：2025-07-13 09:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4u3vl3ih

感觉十分顺理成章的题目。

首先有个结论：$a>b>c$。

$b>c$ 是因为取模的结果不大于模数，主要是 $a>b$，分情况讨论。

- $a<b$：此时 $a\bmod b=a$，即 $c=a$，不符合 $a,b,c$ 两两不同的条件。

- $a=b$：此时 $a\bmod b=0$，即 $c=0$，不符合 $1\le a,b,c\le n$ 的条件。

综上，有 $a>b$，即 $a>b>c$。

我们可以枚举 $a$，再枚举 $b\in [1,a-1]$，最后判断 $c$ 是否合法，因为 $a>b>c$，所以 $c$ 不可能等于 $a,b$，显然其不可能超过 $n$，因此唯一需要判断的就是 $c=0$。

若 $c=0$，则 $b$ 为 $a$ 的因数，我们枚举 $a$，则 $a$ 为答案的贡献就是 $a$ 减去她本身的因数个数。但 $n\le 10^{12}$，暴力枚举会 TLE，所以推一下式子。

$$\sum_{a=1}^n\left(a-\sum_{b=1}^a[b|a]\right)$$

$$\sum_{a=1}^n a-\sum_{a=1}^n\sum_{b=1}^a[b|a]$$

$$\dfrac{n(n+1)}{2} a-\sum_{b=1}^n\sum_{a=1}^n[b|a]$$

$$\dfrac{n(n+1)}{2} a-\sum_{b=1}^n\left\lfloor \dfrac{n}{b}\right\rfloor$$

前半部分是等差数列求和公式，后半部分可以整除分块，时间复杂度 $O(\sqrt{n})$，因为 $n$ 太大了，所以代码全部开了 __int128。


```cpp
#include <iostream>
#include <cstdio>
using namespace std;
const int mod=998244353;
typedef long long ll;
__int128 ans,n,l,r;
ll res,N;
int main(){
	cin>>N;n=N;ans=n*(n+1)/2;
	for(l=1;l<=n;l=r+1){
		r=min(n,n/(n/l));
		ans-=(r-l+1)*(n/l);
	}
	res=(ans%mod+mod)%mod;
	cout<<res<<endl;
	return 0;
}
```

---

### 题解 29：题解：AT_abc414_e [ABC414E] Count A%B=C

- 作者：MaxBlazeResFire（UID 350880）
- 发布时间：2025-07-13 09:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ys1v9cbd

正解显然是先容斥一下然后整除分块优化。这里给出一个**直接正着算出正确答案**的方法。

将 $a\bmod b=c$ 转化为 $a-c=kb$，其中 $k$ 是正整数。显然，$\min\{k,b\}\leq \sqrt N$。于是我们考虑取 $B=10^6$，暴力分别计算 $1\leq b\leq 10^6$ 的答案与 $b>10^6$ 的答案，其中后者用枚举 $k$ 的方式解决。

考虑计算 $b\leq 10^6$ 的答案。暴力枚举 $b$。在此基础上，每给定一个 $k$，$c$ 的取值都由以下两个不等式限制：$1\leq c\leq b-1,c+kb\leq N$。也即对于一个 $k$，其贡献为 $\min\{b-1,N-kb\}$。解不等式 $b-1\leq N-kb$ 可得 $k\leq\lfloor\frac{N+1}{b}\rfloor-1$，其中每一个 $k$ 都会造成 $b-1$ 的贡献，乘起来即可。对于剩余的边角料，我们发现至多有一个 $k$ 即 $k=\lfloor\frac{N+1}{b}\rfloor$，其的贡献为 $\max\{(N+1)\bmod b-1,0\}$。

考虑计算 $b>10^6$ 的答案。暴力枚举 $k$。注意到仍然可以用 $\min\{b-1,N-kb\}$ 计算贡献。仍然考虑谁取最小值，这回条件要转化为 $b\leq\lfloor\frac{N+1}{k+1}\rfloor$，记 $t=\lfloor\frac{N+1}{k+1}\rfloor$，那么 $B+1\leq b\leq t$ 的 $b$ 都会有 $b-1$ 的贡献，等差数列求和即可。$N-kb$ 取最小值的条件则应转化成 $t<b\leq\lfloor\frac{N-1}{k}\rfloor$，拆贡献等差数列求和即可。注意这部分的两个区间都要和 $(B,N]$ 取交之后再计算，不然会算重。

总地来说，答案是

$\displaystyle Ans=\sum_{b=1}^{\min\{N-1,B\}}\left((b-1)(\lfloor\frac{N+1}{b}\rfloor-1)+\max\{0,(N+1)\bmod b-1\}\right)+\sum_{k=1}^{B}\left(\sum_{i=B}^{\lfloor\frac{N+1}{k+1}\rfloor-1}i+\sum_{i=\max\{B+1,\lfloor\frac{N+1}{k+1}\rfloor+1\}}^{\lfloor\frac{N-1}{k}\rfloor}(N-ki)\right)$。

其中求和号不接受下界高于上界的输入。复杂度 $O(\sqrt N)$。

```cpp
inline void solve(){
	scanf("%lld",&n);
	int Ans = 0;
	for( int b = 2 ; b <= min( n - 1 , 1000000ll ) ; b ++ ){
		chkadd( Ans , ( ( n + 1 ) / b - 1 ) % mod * ( b - 1 ) % mod );
		if( ( n + 1 ) % b ) chkadd( Ans , ( n + 1 ) % b - 1 );
	}
	for( int k = 1 ; k <= 1000000 ; k ++ ){
		int t = ( n + 1 ) / ( k + 1 );
		chkadd( Ans , S( 1000000 , t - 1 ) );
		int l = max( 1000001ll , t + 1 ),r = ( n - 1 ) / k;
		if( l <= r ){
			chkadd( Ans , ( r - l + 1 ) % mod * ( n % mod ) % mod );
			chkadd( Ans , ( k * S( l , r ) % mod * ( mod - 1 ) % mod ) );
		}
	}
	printf("%lld\n",Ans);
}
```

---

