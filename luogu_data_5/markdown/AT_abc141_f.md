# AT_abc141_f [ABC141F] Xor Sum 3

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc141_f

## 题目描述

有 $N$ 个非负整数 $A_1,\ A_2,\ ...,\ A_N$。

现在要将其中至少 $1$ 个、至多 $N-1$ 个数涂成红色，其余的涂成蓝色。

一次涂色的**美丽度**定义为“所有红色整数的 $ \text{XOR} $”与“所有蓝色整数的 $ \text{XOR} $”之和。

请你求出所有可能涂色方案中美丽度的最大值。

$ \text{XOR} $ 的定义如下：对于 $n$ 个非负整数 $x_1, x_2, ..., x_n$，它们的 $ \text{XOR} $ $x_1 \oplus x_2 \oplus ... \oplus x_n$ 定义为：

- 将 $x_1, x_2, ..., x_n$ 都用二进制表示后，对于每一个 $2^k(k \geq 0)$ 位，如果这些数中该位为 $1$ 的个数是奇数，则 $ \text{XOR} $ 的该位为 $1$，否则为 $0$。

例如，$3 \oplus 5 = 6$。

## 输入格式

输入从标准输入读入，格式如下：

> $N$ $A_1$ $A_2$ $...$ $A_N$

## 输出格式

输出最大美丽度。

## 样例

### 样例输入 #1

```text
3
3 6 5
```

### 样例输出 #1

```text
12
```

### 样例输入 #2

```text
4
23 36 66 65
```

### 样例输出 #2

```text
188
```

### 样例输入 #3

```text
20
1008288677408720767 539403903321871999 1044301017184589821 215886900497862655 504277496111605629 972104334925272829 792625803473366909 972333547668684797 467386965442856573 755861732751878143 1151846447448561405 467257771752201853 683930041385277311 432010719984459389 319104378117934975 611451291444233983 647509226592964607 251832107792119421 827811265410084479 864032478037725181
```

### 样例输出 #3

```text
2012721721873704572
```

## 提示

## 限制

- 所有输入均为整数。
- $2 \leq N \leq 10^5$
- $0 \leq A_i < 2^{60}\ (1 \leq i \leq N)$

## 样例解释 1

当将 $(3, 6, 5)$ 分别涂成 $(蓝, 红, 蓝)$ 时，美丽度为 $6 + (3 \oplus 5) = 12$。不存在比 $12$ 更高的美丽度方案，所以答案为 $12$。

## 样例解释 3

$A_i$ 以及答案可能不会被 $32$ 位整数型所容纳。

由 ChatGPT 4.1 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：ABC141F

- 作者：NatsuYume_（UID 740322）
- 发布时间：2023-12-22 09:49
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/ma4qw8kd

偶然找到的线性基好题。

考虑 $s=\bigoplus x_i$，则此时 $b=s\oplus a$，问题变为 $\max(a+(s\oplus a))$。

然后观察 $s$，有一个很典的想法是，$s$ 为 $0$ 的位上，$a$ 如果是 $0$ 则会产生 $0$ 的贡献，否则产生 $2$，$s$ 为 $1$ 的位则稳定产生 $1$ 的贡献，结合异或本质理解。

所以现在要求 $x_i$ 的一个子集的异或和中 $s$ 所有 $0$ 的位组成的值的 $\max$。这显然是一个线性基，具体实现是将所有 $x$ 按位与一个取反后的 $s$，再插入线性基。

code：

```cpp
int n,m;ll c[N];
struct XXJ{
	ll a[63];
	il void insert(ll x){
		drep(i,59,0){
			if(!(x>>i&1ll))continue;
			if(a[i])x^=a[i];
			else{a[i]=x;return;}
		}
	}
	il ll query(ll x){
		drep(i,59,0)if((x^a[i])>x)x=x^a[i];
		return x;
	}
}T;
void Yorushika(){
	scanf("%d",&n);
	ll sum=0;
	rep(i,1,n)scanf("%lld",&c[i]),sum^=c[i];
	rep(i,1,n)T.insert(c[i]&(~sum));
	printf("%lld\n",2*T.query(sum)-sum);
}
signed main(){
	int t=1;
	//	scanf("%d",&t);
	while(t--)
		Yorushika();
}
```

---

### 题解 2：题解 [ABC141F] Xor Sum 3

- 作者：Lskkkno1（UID 88471）
- 发布时间：2020-03-24 20:16
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/fre2si4u

- [AT4835 [ABC141F] Xor Sum 3](https://www.luogu.com.cn/problem/AT4835)

### 题目描述：

给定一个长度为 $N$ 的序列  $(N \le 10^5)$。

要你把这个序列划分成两个集合。

最后答案等于第一个集合中所有元素的异或和（$\operatorname{xor}$）加上第二个集合中所有元素的异或和。

最大化答案。

### 正解 

一般看到**位运算**都会要先去把每一位分开考虑。

假如这一位有奇数个 1，那么无论怎么拆分成两个集合这一位始终有 1 的贡献。

所以先把奇数个 1 的贡献给算出来，不加以考虑。

假如这一位有偶数个 1，那么这一位的所有数异或起来结果肯定是 0。

设分成两个集合之后，两个集合不考虑奇数个 1 的位个话，异或和分别为 $x_1$, $x_2$。

就有 $x_1 \operatorname{xor}x_2$ 等于 0，也就是说 $x_1=x_2$。 

那么只要让其中一个数最大，另一个数会等于这个数，答案也就是最大的。

这一步可以用**线性基**做，时间复杂度$O(n\log n)$。

$\color{DeepSkyBlue} Code :$



```cpp
#include <bits/stdc++.h>
#define MAX 100005
#define bit(x) (1ll << x)

using namespace std;

int n;
int cnt[64];
long long a[MAX], ans;

inline long long Rd() {
	long long x = 0; char ch = getchar();
	while(!isdigit(ch)) ch = getchar();
	while(isdigit(ch)) x = x * 10 + ch - '0', ch = getchar();
	return x;
}

struct linear_base {
	long long u[60];
	inline void insert(long long val) {
		for(int i = 59; i >= 0; --i) {
			if(val & bit(i)) {
				if(u[i]) val ^= u[i];
				else {
					u[i] = val;
					return;
				}
			}
		}
	}
	inline long long query() {
		long long res = 0;
		for(int i = 59; i >= 0; --i)
			if((res ^ u[i]) > res) res ^= u[i];
		return res;
	}
}lsk;

int main() {
	n = Rd();
	for(int i = 1; i <= n; ++i) {
		a[i] = Rd();
		for(int j = 59; j >= 0; --j)
			if(a[i] & bit(j)) ++cnt[j];
	}
	
	for(int i = 59; i >= 0; --i) {
		if(cnt[i] & 1) {
			ans += bit(i);
			for(int j = 1; j <= n; ++j) {
				if(a[j] & bit(i)) {
					a[j] ^= bit(i);
				}
			}
		}
	}
	for(int i = 1; i <= n; ++i) lsk.insert(a[i]);

	cout << ans + 2ll * lsk.query() << endl;
	return 0;
}

```

---

### 题解 3：ABC141F

- 作者：541forever（UID 360977）
- 发布时间：2023-02-26 17:26
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/s44li1jt

**题意**

给出 $n$ 个数，你需要将其划分为两个集合，使得两个集合的异或和之和最大。

**Solution**

看上去是一道经典题？考虑在二进制下自高向低逐位计算，该位为 $1$ 的出现次数为奇数是可以发现无论如何划分总有一组算到会算到这一位的贡献，那么我们只需考虑出现次数数为偶数的位。考虑将所有数的个数为奇数的位置 $1$ 置为 $0$（因为这些位的贡献已经算过了），那么现在对于每一位而言，它们 $1$ 的出现次数皆为偶数。那么我们不难发现，无论如何划分这两组，他们的异或和都一定相等，因此直接用线性基选出最大的一组的异或和即可。

代码也十分的精简。
```cpp
#include<bits/stdc++.h>
using namespace std;
const int MAXN=100000;
int n,cnt[62];
long long ans,val[62],a[MAXN+2]; 
void insert(long long x){
	for(int i=60;i>=0;--i){
		if((x>>i)&1){
			if(val[i]){
				x^=val[i]; 
			}else{
				val[i]=x;
				break;
			}
		}
	}
}
long long query(){
	long long ans=0;
	for(int i=60;i>=0;--i){
		ans=max(ans,ans^val[i]);
	}
	return ans;
}//线性基 
signed main(){
	scanf("%d",&n);
	for(int i=1;i<=n;++i){
		scanf("%lld",&a[i]);
		for(int j=0;j<60;++j){
			if((a[i]>>j)&1){
				++cnt[j];//统计出现次数 
			}
		}
	}
	for(int i=0;i<60;++i){
		if(cnt[i]&1){
			ans+=(1ll<<i);
			for(int j=1;j<=n;++j){
				if(a[j]&(1ll<<i)){
					a[j]^=(1ll<<i);//若出现次数为偶数，删去该位的 1 
				}
			}
		}
	}
	for(int i=1;i<=n;++i){
		insert(a[i]);
	}
	ans+=query()<<1ll;
	printf("%lld\n",ans);
	return 0;
}
```

---

### 题解 4：题解：AT_abc141_f [ABC141F] Xor Sum 3

- 作者：Yan719（UID 658291）
- 发布时间：2025-11-25 15:09
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/icdsf8nl

## [abc 141 f](https://atcoder.jp/contests/abc141/tasks/abc141_f?lang=en)

### 题意

给定 $n$ 个非负整数 $a_1, a_2, \dots, a_n$，将这些数分为 $A, B$ 两个集合（不能为空），使得 $A$ 集合内元素异或值加上 $B$ 集合内元素异或值最大。

求出最大值。

### 思路

我们假设当前分到 $A$ 集合中的数的异或值为 $x$，所有数的异或值为 $y$。

那么，我们就是要求出 $x + (x \oplus y)$ 的最大值。

我们考虑 $y$ 的每一位，假设当前是第 $i$ 位：

- 如果当前这一位为 $1$，那么 $x$ 的这一位无论是 $1$，还是 $0$，$x, x \oplus y$ 的这一位的总和都是 $1$，也就是说这一位的贡献永远是 $2 ^ i$。
- 如果当前这一位为 $0$，那么，我们肯定希望 $x, x \oplus y$ 在这一位都是 $1$，但是，显然的，我们很难做到让这样的每一位的贡献都是 $2 \times 2 ^ i$。

所以，我们只考虑 $y$ 为 $0$ 的每一位，求出这些位的异或最大值。

### 代码

```cpp
#include <bits/stdc++.h>

using namespace std;
using ll = long long;

const int N = 1e5 + 10;

int n, m;
ll a[N], s, b[N], ans;

int main() {
    ios::sync_with_stdio(0), cin.tie(0);
    cin >> n;
    for (int i = 1; i <= n; i++) cin >> a[i], s ^= a[i];

    for (int i = 1; i <= n; i++) {
        ll x = a[i] & (s ^ ((1ll << 60) - 1));
        sort(b + 1, b + m + 1);
        for (int j = m, k = 60; j >= 1; ) {
            for (; k >= 0 && !(b[j] >> k); k--);
            ll t = b[j];
            for (j--; j >= 1 && (b[j] >> k) == 1; b[j] ^= t, j--);
        }

        sort(b + 1, b + m + 1);
        for (int k = 60, j = m; k >= 0; k--) {
            if (x & (1ll << k)) {
                for (; j >= 1 && (b[j] >> k) > 1; j--);
                if ((b[j] >> k) == 1) x ^= b[j];
            }
        }

        if (x) b[++m] = x;
    }

    sort(b + 1, b + m + 1);
    for (int i = 60, j = m; i >= 0; i--) {
        if (ans & (1ll << i)) continue;
        for (; j >= 1 && (b[j] >> i) > 1; j--);
        if ((b[j] >> i) == 1) ans ^= b[j];
    }
    cout << ans + (s ^ ans);
    return 0;
}
```

---

### 题解 5：题解：AT_abc141_f [ABC141F] Xor Sum 3

- 作者：JackChen1208（UID 571865）
- 发布时间：2025-10-29 16:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/czc1xa6k

线性基好题。

被错误的贪心（ $70$ 分）折腾了两天，但确实收获满满。

## 初见

红蓝分组，对称性明显，直接特殊化，设染成红的异或和为 $x$，所有数的异或和为 $s$，那么不难发现蓝的异或和就是 $s \oplus x$，需要最大化的值就是 $(s \oplus x) + x$。

~~然后折磨开始。~~

## 渐入

容易想到按位看待这个式子。

定义 $s_i$ 为 $s$ 的第 $i$ 位。

假设 $s_i = 1$，那么我们发现无论 $x_i$ 为 $1$ 还是 $0$，最终结果上一这一为是 $1$，毫无改变。但是假设 $s_i = 0$，$x_i = 0$ 时最终结果一定为 $0$，而 $x_i = 1$ 时，最终一定产生进位，使得答案变大。

可以由此总结得到：我们希望 $s_i = 0$ 时，$x_i$ 尽量为 $1$，更形式化地表达——我们希望 $x \& (\sim s)$ 更大。

## 深入

由于 $\sim s$ 为定值，相当于一个位掩，而 $x$ 则由选出原集合中若干个数异或得到，因此考虑线性基贪心。

先对原集合求线性基，令 $b_i$ 为原集合第 $i$ 位的基向量，则在贪心时比较 $(res \oplus b_i) \& (\sim A)$ 与 $res \& (\sim A)$ 的大小，得到最大的 $res$，最后代入 $(s \oplus x) + x$ 进行计算，就可以得到答案......了吧？

一测样例全过，交上去只有 $70\%$ 的点。

## 低谷

这里给出一组以上做法的反例：

```
3
2 7 9
```

正确的答案：

```
(12 ^ 7) + 7 = 18
```

以上做法的答案：

```
(12 ^ 14) + 14 = 16
```

那么问题在哪？

我们考虑不带位掩时，线性基贪心的正确性：

> 最简线性基保证了主元位一定是其最高位，且其它位要么是0，要么是与主元位强相关的自由元位。
> 
> 当我们按位从大到小贪心地尝试去组成最大的数时，我们优先保证了更大的主元位，因此得到的答案一定时最大的；而如果保证较小的自由元位，那么就会使得更大的主元位缺失，从而使得得到的答案不优。
>
> 总结一下就是“高位优先，无后效性”的原则。

在投影后，我们对原始集合构建的线性基就不再是行阶梯形，其最高有效位不一定是其主元位，而我们考虑选择基向量时，却依然以其主元位为标准，这导致了我们实际上没有按照”高位优先“的顺序在贪心；另一方面，在投影下我们的原始线性基不是最简的线性基，这导致了后效性的产生（我们需要考虑撤回前面的选择来最优化解）。最终导致我们“照本宣科”的贪心不正确。

## 柳暗花明

考虑恒等式：~~（不知道的下次就知道了）~~

$$
a + b = (a \oplus b) + 2 \cdot (a \& b) 
$$

将我们的目标式子代入可以得到：

$$
(s \oplus x) + x = 
s + 2 \cdot (x \& (x \oplus s))
$$

又有恒等式：

$$
x \oplus s = (s \& (\sim x)) | ((\sim s) \& x)
$$

又因为按位与对按位或线性（即满足分配律；较难想到，但不难证明）：

$$
\begin{aligned}
& s + 2 \cdot (x \& (x \oplus s)) \\
= & s + 2 \cdot (x \& ((s \& (\sim x)) | ((\sim s) \& x))) \\
= & s + 2 \cdot ((x \& s \& (\sim x)) | (x \& (\sim s) \& x)) \\
= & s + 2 \cdot (x \& (\sim s))
\end{aligned}
$$

可以看到我们最大化 $x \& (\sim s)$ 的想法确实是正确的（因此也可以用"渐入"部分中按位看的角度来解释这个式子），而且这个式子更进一步地给出了答案和 $x \& (\sim s)$ 的关系。

那么究竟如何正确地求出最大的 $x \& (\sim s)$ 呢？

注意到 $x$ 的本质为 $\bigoplus a_i$，而类似按位与对按位或，按位与对按位异或也线性，所以有：

$$
x \& (\sim s) = \bigoplus (a_i \& (\sim s))
$$

所以直接在插入线性基的时候按位与上 $\sim s$ 就可以了。

从另一种角度看，也可以理解为先求了原始集合受位掩投影后的集合，再对这个集合求其线性基并进行正确的贪心，而上述过程则证明了这样做的正确性。

## AC 代码

目前写过最长的一篇题解，但确实学到了很多有关位运算的性质，加深了对线性基的理解，在这里也分享给大家。

上位蓝。

```cpp
#include<iostream>

int n;
long long sum, a[100005];

struct linearBase {
    long long content[64];
    
    void insert(long long x) {
        for (int i = 60; i >= 0; i--)
            if (x & (1ll << i)) {
                if (!content[i]) {
                    content[i] = x; return;
                }
                x ^= content[i];
            }
    }
}xorBase;

int main() {
    std::cin>>n;
    for (int i = 1; i <= n; i++) {
        std::cin>>a[i]; sum ^= a[i];
    }
    
    long long res = 0, mask = ~sum;
    for (int i = 1; i <= n; i++) xorBase.insert(a[i] & mask);
    for (int i = 60; i >= 0; i--)
        if ((res ^ xorBase.content[i]) > res) res ^= xorBase.content[i];

    std::cout<<sum + (res << 1)<<"\n";
}
```

---

### 题解 6：[ABC141F] Xor Sum 3 题解

- 作者：robinyqc（UID 338632）
- 发布时间：2023-12-18 16:32
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/8pfonfxf

### 题意简述

给定 $n$ 个数 $A = \{a_i\}$。将 $A$ 任意划分成两个非空集合 $U, V$，设 $b$ 为 $U$ 的按位异或和，$r$ 为 $V$ 的按位异或和。输出 $b + r$ 的最大值。$n\leq 10^5, 0\leq a_i< 2^{60}$。

### 解题思路

有一个比较明显的观察：$b \oplus r$ 是全局异或和，是个定值。不妨设这个值为 $x$。设 $v_i$ 表示二进制下 $v$ 从低到高第 $i$ 位。

若 $x_i = 1$，可以发现，无论怎么划分集合，$b_i$ 和 $r_i$ 中有且仅有一个为 $1$。所以，这一位对答案的贡献是个定值：$2^i$。

现在我们**只考虑 $x_i = 0$ 的位**，有 $b_i = r_i$。因此只看这些位的话，$b = r$。最大化 $b + r$，就是最大化 $b$。我们相当于要最大化一个子集的异或和。这个用线性基容易解决。

一个减少细节的结论是，因为 $a\oplus b \leq a + b$，所以 $a_1\oplus a_2\oplus a_3\dots\leq a_1 + a_2\oplus a_3\oplus\dots$。因此若 $U = A$，并不会影响答案。

### 代码实现

```rust
use proconio::input;

struct HamelBasis
{
    basis: [i64; 60]
}

impl HamelBasis
{

    pub fn insert(self: &mut Self, x: i64) 
    {
        let mut x = x;
        for i in (0..60).rev() {
            if ((x >> i) & 1) == 1 {
                if self.basis[i] == 0 {
                    self.basis[i] = x;
                    break;
                }
                else {
                    x ^= self.basis[i];
                }
            }
        }
    }

    pub fn max(self: &Self) -> i64
    {
        let mut res = 0i64;
        for i in (0..60).rev() {
            if ((res >> i) & 1) == 0 && self.basis[i] != 0 {
                res ^= self.basis[i];
            }
        }
        res
    }
}

fn main()
{
    input! {
        n: usize,
        mut a: [i64; n]
    }
    let mut xor_sum = 0i64;
    for i in 0..n {
        xor_sum ^= a[i];
    }
    let mut ans = 0i64;
    for i in 0..60 {
        if ((xor_sum >> i) & 1) == 1 {
            ans += 1i64 << i;
            let x = 1i64 << i;
            for v in &mut a {
                if ((*v >> i) & 1) == 1 {
                    *v ^= x;
                }
            }
        }
    }
    let mut hb = HamelBasis { basis: [0; 60] };
    for i in a {
        hb.insert(i);
    }
    println!("{}", hb.max()* 2 + ans);
}
```

---

### 题解 7：题解 AT4835 【[ABC141F] Xor Sum 3】

- 作者：Leasier（UID 201007）
- 发布时间：2022-02-19 16:28
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/2o5fzg2f

本题解将介绍两种做法。

1. 模拟退火

前置芝士：[模拟退火](https://oi-wiki.org/misc/simulated-annealing/)、[线性基](https://oi-wiki.org/math/basis/)

看到求极值的题没有思路，考虑模拟退火。

考虑设定一个初始状态，不难想到将子集最大异或和设为初始状态，每次尝试更新最优解的过程就直接随机一个 $[1, n]$ 的整数 $pos$，并尝试将当前异或和异或 $a_{pos}$。

由于直接模拟退火过不去第三个样例，我们直接小数据爆搜即可。

但~~很可恶的是~~我们伟大的 AT 卡了模拟退火，模拟退火会 WA on #24 和 #25。

代码看看就好。

代码：
```cpp
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>

typedef long long ll;

const int N = 1e5 + 7, M = 59;
const double eps = 1e-9;
bool flag = false;
ll a[N], b[M + 7];

inline void insert(ll x){
	for (int i = M; i >= 0; i--){
		if (x >> i & 1){
			if (b[i] == 0){
				b[i] = x;
				return;
			}
			x ^= b[i];
		}
	}
	flag = true;
}

inline ll max(ll a, ll b){
	return a > b ? a : b;
}

ll dfs(int cur, int n, ll x, ll y){
	if (cur > n) return x + y;
	int cur_i = cur + 1;
	return max(dfs(cur_i, n, x, y ^ a[cur]), dfs(cur_i, n, x ^ a[cur], y));
}

inline ll get_max(){
	ll ans = 0;
	for (int i = M; i >= 0; i--){
		ans = max(ans, ans ^ b[i]);
	}
	return ans;
}

inline int rand32(){
#if RAND_MAX == 0x7fff
	return rand() * rand();
#else
	return rand();
#endif
}

inline ll sa(int n, ll val, ll sum){
	ll ans = (val != sum || flag) ? val + (sum ^ val) : 0;
	double temp = 1e9;
	while (fabs(temp) > eps){
		int pos = rand32() % n + 1;
		ll t = val ^ a[pos], cur_ans = t + (sum ^ t);
		if (ans < cur_ans){
			if (val != sum || flag) ans = cur_ans;
			val = t;
		} else if (exp(-(ans - cur_ans) / temp) > 1.0 * rand() / RAND_MAX){
			val = t;
		}
		temp *= 0.98;
	}
	return ans;
}

int main(){
	int n;
	ll sum = 0;
	scanf("%d", &n);
	srand(time(NULL));
	for (int i = 1; i <= n; i++){
		scanf("%lld", &a[i]);
		sum ^= a[i];
		insert(a[i]);
	}
	if (n <= 20){
		printf("%lld", dfs(1, n, 0, 0));
	} else {
		printf("%lld", sa(n, get_max(), sum));
	}
	return 0;
}
```
2. 线性基

前置芝士：[线性基](https://oi-wiki.org/math/basis/)

考虑全局异或和中的一位 $S_i$。

- $S_i = 1$

显然构成答案的两个异或和的第 $i$ 位一定为 $0$ 和 $1$，于是直接将答案加上 $2^i$ 即可。

- $S_i = 0$

显然构成答案的两个异或和的第 $i$ 位一定为全 $0$ 或全 $1$。

于是去除 $S_i = 1$ 的位的影响后跑子集最大异或和，答案为 $S_i = 1$ 的答案加上 $2 \times$ 子集最大异或和。

代码：
```cpp
#include <stdio.h>
#include <math.h>

typedef long long ll;

const int N = 1e5 + 7, M = 59;
ll a[N], b[M + 7];

inline void insert(ll x){
	for (int i = M; i >= 0; i--){
		if (x >> i & 1){
			if (b[i] == 0){
				b[i] = x;
				return;
			}
			x ^= b[i];
		}
	}
}

inline ll max(ll a, ll b){
	return a > b ? a : b;
}

inline ll get_max(){
	ll ans = 0;
	for (int i = M; i >= 0; i--){
		ans = max(ans, ans ^ b[i]);
	}
	return ans;
}

int main(){
	int n;
	ll sum = 0, ans = 0;
	scanf("%d", &n);
	for (int i = 1; i <= n; i++){
		scanf("%lld", &a[i]);
		sum ^= a[i];
	}
	for (int i = 0; i <= M; i++){
		if (sum >> i & 1){
			ll cur = 1ll << i;
			ans += cur;
			for (int j = 1; j <= n; j++){
				if (a[j] >> i & 1) a[j] ^= cur;
			}
		}
	}
	for (int i = 1; i <= n; i++){
		insert(a[i]);
	}
	printf("%lld", ans + get_max() * 2);
	return 0;
}
```

---

### 题解 8：题解：AT_abc141_f [ABC141F] Xor Sum 3

- 作者：TokenisBomb_Hmy（UID 1412699）
- 发布时间：2026-12-10 19:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ruenrxpl

## 前情提要

[P17127 [ICPC 2025 Shanghai R] Gemcrate](https://www.luogu.com.cn/problem/P17127) 是该题的同构。

有关该题的做法，请参考 [My solution](https://www.luogu.com.cn/article/4lh6cius)。

## Solution

发现该题求的是最大划分异或和。

问题即为 $n$ 个数分成非空红蓝两组，$s_1$ 为红组数的异或和，$s_2$ 为蓝组数的异或和，要求最大化 $s_1+s_2$。

设 $n$ 个数的总异或和为 $x$，不难发现 $s_2 = x \oplus s_1 $，目标变成最大化 $s_1 + x \oplus s_1$。

观察 $s_1$ 什么时候取最优，考虑按位分析异或的贡献：

- 如果 $x$ 的某一位为 $1$：$s_1$ 与 $x\oplus s_1$ 在这一位一定一个是 $0$、一个是 $1$，该位贡献固定；
- 如果 $x$ 的某一位为 $0$：$s_1$ 与 $x\oplus s_1$ 在这一位取值相同，可以同时为 $1$ 拿到双倍贡献。

记 $m = (2^{60}-1)\oplus x$，问题转化为选出合法子集异或 $s_1$，最大化 $s_1 \& m$。任意区间/子集异或可以表达为两个前缀异或的异或，因此把所有前缀异或 `pre[i] & m` 插入线性基，$s1$ 的最大值即为该线性基中的最大异或和。进而答案为 $x +s_1 \times 2$。

## Code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define HMY return
int a[500005];
struct BinaryXor{
    int d[65],p[65],cnt=0;
    BinaryXor(){
        memset(p,0,sizeof(p));
        memset(d,0,sizeof(d));
        cnt=0;
    }
    void insert(int x){
        for(int i=59;i>=0;i--){
            if(x&(1ll<<i)){
                if(!p[i]){
                    p[i]=x;
                    HMY;
                }
                x^=p[i];
            }
        }
    }
    void build(){
        for(int i=59;i>=0;i--){
            if(!p[i]) continue;
            for(int j=i-1;j>=0;j--){
                if(p[i]&(1ll<<j)){
                    p[i]^=p[j];
                }
            }
        }
        cnt=0;
        for(int i=0;i<=59;i++) if(p[i]) d[cnt++]=p[i];
    }
    int query(int k){
        int ans=0;
        if(k>=(1ll<<cnt)) HMY ans;
        for(int i=0;i<cnt;i++){
            if(1ll&(k>>i)) ans^=d[i];
        }
        HMY ans;
    }
};
void solve(){
    BinaryXor s;
    int x=0,n;
    cin>>n;
    vector<int> pre(n+1,0);
    for(int i=1;i<=n;i++){
        cin>>a[i];
        pre[i]=pre[i-1]^a[i];
        x^=a[i];
    }
    int mask=(1ll<<60)-1;
    int m=mask^x;
    for(int i=0;i<=n;i++)
        s.insert(pre[i]&m);
    s.build();
    int ans=s.query((1ll<<s.cnt)-1);
    cout<<x+ans*2<<'\n';
}
signed main(){
    ios::sync_with_stdio(false);cin.tie(0);
    int t=1;
    while(t--) solve();
    HMY 0;
}
```

---

### 题解 9：题解：AT_abc141_f [ABC141F] Xor Sum 3

- 作者：stripe_python（UID 928879）
- 发布时间：2026-11-16 21:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8pqi31pi

题意即选定 $U$ 的非空真子集 $S \subset U$ 最大化 $\bigoplus\limits_{i \in S} i+\bigoplus\limits_{i \in (U\setminus S)}i$。

令 $c=\bigoplus\limits_{i \in U} i,x=\bigoplus \limits_{i \in S} i$，转化为 $x+(x \oplus c)$ 的最大值。

对 $c$ 拆位考虑。分讨 $x,c$ 在 $d$ 位上的取值可得：

- 若 $c$ 的 $d$ 位为 $1$，恒有 $2^d$ 贡献。
- 若 $c$ 的 $d$ 位为 $0$，$x$ 为 $0$ 时无贡献，$x$ 为 $1$ 时有 $2^{d+1}$ 贡献。   
  设这样的 $d$ 构成集合 $D$。

只保留 $a_i$ 在 $d \in D$ 上的位，用异或线性基求 $x_{\max}$ 即可。

复杂度 $O(n\log V)$。[submission](https://atcoder.jp/contests/abc141/submissions/80893060)。

---

### 题解 10：题解：AT_abc141_f [ABC141F] Xor Sum 3

- 作者：Ch1haya_Soy0（UID 547658）
- 发布时间：2024-10-03 20:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1cfhmuza

[原题传送门](https://atcoder.jp/contests/abc141/tasks/abc141_f)

对于位运算题目，考虑按位处理。我们发现，对于二进制第 $i$ 位，如果数组中在第 $i$ 位二进制值为 $1$ ，则答案中第 $i$ 位值必为一，否则为 $0$ 或 $2$。

对于后面一种情况，我们运用线性基进行求解。


```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=1e5+10,M=61;//M要开到60 
int n,a[N],b[70],sum,ans;
bool used[70];
void ins(int x){//线性基板子 
	for(int i=M;i>=0;i--){
		if((x&(1ll<<i))==0) continue;//在这里一定要写1ll 
		if(!b[i]){
			b[i]=x;
			return ;
		}
		else x^=b[i];
	}
}
int qmax(){
	int cnt=0;
	for(int i=M;i>=0;i--){
		if((cnt^b[i])>cnt) cnt=cnt^b[i];
	}
	return cnt;
}
signed main(){
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		sum^=a[i];
	}
	for(int i=0;i<=M;i++){
		if((1ll<<i)&sum){
			ans+=(1ll<<i);
			for(int j=1;j<=n;j++){
				if(a[j]&(1ll<<i)){//我们不处理答案中有的位数 
					a[j]-=(1ll<<i);
				}
			}
		}
	}
	for(int i=1;i<=n;i++) ins(a[i]);
	cout<<ans+2*qmax(); 
}
```

---

### 题解 11：题解：AT_abc141_f [ABC141F] Xor Sum 3

- 作者：NyaingCBC（UID 581015）
- 发布时间：2024-08-16 21:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/owey6rzm

## 思路分析

首先，遇到这种二进制相关的题，我们就要考虑从二进制位的角度按位分析。

先看一下每一位为一的数的个数。最简单的情况就是奇数个。因为无论你怎么分，总是有一边有，有一边没有，可以提前统计了，然后消除掉这些位。

偶数个的最难搞：你不一定能够保证左右都可以分到一，有的位甚至是因为没有数才是偶数个！

这有点难搞，但是实际上我们可以发现一个性质：当一边最优的时候另一边一定也最优。为什么呢？你想想，每一位的个数都是偶数个，所以异或起来的值就是 $0$。然后左右两边都是通过异或得到的，也就是说两边的数异或起来就是 $0$。所以两边相等啊！

好了，现在要做的就是从数组 $a$ 中选出一些数，使得其异或值最大。熟悉吗？线性基板子。

代码如下：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n, v[100005], cnt[60], lib[60], ans;
inline void add(const int& v) {
	for (int i = 0; i < 60; ++i)
		cnt[i]^=((v>>i)&1);
}
inline void ins(int v) {
	for (int i = 59; i >= 0; i--)
		if (v & (1ll << i))
			if (lib[i]) v ^= lib[i];
			else return void(lib[i] = v);
}
inline int que(int v) {
	for (int i = 59; i >= 0; i--)
		if ((v ^ lib[i]) > v) v ^= lib[i];
	return v;
}
signed main() {
	ios::sync_with_stdio(0);
	cin >> n;
	for (int i = 1; i <= n; ++i)
		cin >> v[i], add(v[i]);
	for (int i = 0; i < 60; ++i)
		if (cnt[i]) {
			for (int j = 1; j <= n; ++j)
				if (v[j] & (1ll << i)) v[j] ^= (1ll << i);
			ans |= (1ll << i);
		}
	for (int i = 1; i <= n; ++i) ins(v[i]);
	cout << ans + (que(0) << 1) << endl;
	return 0;
}
```

---

