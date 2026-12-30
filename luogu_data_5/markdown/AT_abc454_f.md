# AT_abc454_f [ABC454F] Make it Palindrome 2

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心, 差分
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc454_f

## 题目描述

给定一个正整数 $N$、一个正整数 $M$，以及一个长度为 $N$ 的整数序列 $A=(A_1,A_2,\ldots,A_N)$。保证 $A$ 的每个元素都在 $0$ 到 $M-1$ 之间（包含 $0$ 和 $M-1$）。

你可以对整数序列 $A$ 进行如下操作任意次（可以为零次）：

- 选择一对整数 $(l,r)$，满足 $1\le l\le r\le N$，然后把所有的 $A_i$（$i=l,l+1,\ldots,r$）替换为 $(A_i+1)\bmod M$。

请你求出，将 $A$ 变为回文序列所需的最少操作次数。

这里，若对于所有 $i=1,2,\ldots,N$ 都有 $A_i=A_{N+1-i}$，则称 $A$ 是回文序列。

现在有 $T$ 组测试数据，请依次解答每组测试数据。

## 输入格式

输入从标准输入读入，格式如下：

> $T$  
> $\text{case}_1$  
> $\text{case}_2$  
> $\vdots$  
> $\text{case}_T$

每组测试数据格式如下：

> $N$  $M$  $A_1$  $A_2$  $\ldots$  $A_N$

## 输出格式

对于每组测试数据，输出相应的答案，每个答案单独占一行。

## 样例

### 样例输入 #1

```text
3
4 5
0 3 1 2
1 20260418
454
7 12
3 1 4 1 5 9 2
```

### 样例输出 #1

```text
3
0
5
```

## 提示

### 样例解释 1

考虑第一组数据。

可以通过三次操作将 $A$ 变为回文序列，过程如下：

- 选择 $l=2,r=4$。此时 $A$ 变为 $(0,4,2,3)$。
- 选择 $l=3,r=4$。此时 $A$ 变为 $(0,4,3,4)$。
- 再选 $l=3,r=4$。此时 $A$ 变为 $(0,4,4,0)$。

无法用更少的操作将 $A$ 变为回文序列，因此输出 $3$。

### 数据范围

- $1\le T$
- $1\le N\le 2\times 10^5$
- $1\le M\le 10^9$
- $0\le A_i < M$
- 所有输入均为整数
- 所有测试数据中 $N$ 之和不超过 $2\times 10^5$。

由 ChatGPT 5 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：坠机：AT_abc454_f [ABC454F] Make it Palindrome 2

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-04-19 18:52
- 点赞：19
- 原文链接：https://www.luogu.com.cn/article/bh8eflbt

:::info[[什么样的人生是失败的？（第十弹）](https://www.luogu.com.cn/article/doj7axks)]
点击标题可以看见上一次坠机。

怎么把分店都开到 abc 来了，这不对吧？

闪击 ABC 成功，D 看错题手滑加强一万倍大战 5min 写完过样例然后吃一发罚又调了 10min，这就是傻逼我说白了。

看对题秒掉以后开 E 大战 40min 无法战胜，这就是区。

开 E 前看了眼榜发现 Floweryhb 怎么跳 E 过 F 了，于是决定开 F，大战不到 25min 以后切掉了。

还剩 10min，金 perf，开香槟！

看了 5min E 还是不会，看看大家的分。

？！全过 G 了？！

开 G 看眼吧。

？！dsu on tree 板子？！

还能蒸吗！几点了？21:37 /hec

---

配几个图。

![](https://cdn.luogu.com.cn/upload/image_hosting/ivhy4xfg.png)

![](https://cdn.luogu.com.cn/upload/image_hosting/v1q7st5d.png)

![](https://cdn.luogu.com.cn/upload/image_hosting/mm5orht1.png)

![](https://cdn.luogu.com.cn/upload/image_hosting/u454wmd1.png)

一定要把题开全。

@flc_love_dsu 一定要开到 dsu 的题。
:::

ABCDF 遗憾离场。

为什么会变成这样子呢？我问我自己。

---

区间加 $1$ 并取模，要求最终得到回文串。

显然对应点其实是在做环上追逐的一个问题，于是考虑对应位减一下变成差值。

奇数长度的序列中间那个数可以直接扔出去不管。

假设你是用左边减去右边，那么同时增加左右等于不改。

注意到第一个通过平衡达到不改的数，比其更靠近中间的位置一定也会被覆盖，所以也不改。

所以会修改的恰好是一个区间，并且我们可以通过加左边或者加右边做到区间加 $1$ 或减 $1$。

于是就变成一个序列，**区间**加 $1$ 或减 $1$ 并对 $m$ 取模，变成全 $0$ 串的最小步数。

区间修改，考虑差分一下变成单点修改。

于是就变成一个序列，**单点**加 $1$ 或减 $1$ 并对 $m$ 取模，变成全 $0$ 串的最小步数。

显然操作 $m$ 次和不操作同义，不知道为啥赛时纠结了好一会能不能直接取模。

一个点变成 $0$ 有两种手段，其一是直接全部减掉，代价是 $a_i$，其二是加到 $m$ 取模归零，代价是 $m-a_i$。

然后你注意到我们把原题面转化成了差分形式，一个区间操作由一个加法和一个减法组成，所以总代价其实是上述两个手段分别统计代价后的较大值。

考虑贪心。

假设现在我们全部选择方案一操作，如果我们把一个点扔到方案二，扔哪个最优呢？

显然是最大的那个，方案一减少的最多，方案二增加的最少，所以这个贪心是正确的。

排序后扫一遍过去动态维护方案一和方案二分别需要承担的代价即可，答案就是最小值。

时间复杂度 $O(n\log n)$，瓶颈在于排序。

```cpp
#include<bits/stdc++.h>
#define eps (1e-12)
#define inf ((int)1e18)
#define lowbit(x) ((x)&(-(x)))
#define mod 998244353
#define int long long
#define N 200005
using namespace std;
inline char get_char(bool op);
inline int read();
inline void print(int x);
inline int qpow(int a,int b=mod-2);
inline int gcd(int a,int b);
int a[N];
int b[N];
inline void solve(){
    int n,m;
    cin>>n>>m;
    for(int i=1;i<=n;i++)
    cin>>a[i];
    for(int i=1;i<=n;i++)
    a[i]-=a[n-i+1];
    n/=2;
    for(int i=1;i<=n;i++)
    a[i]%=m,a[i]+=m,a[i]%=m;
    for(int i=n;i;i--)
    a[i]-=a[i-1];
    int sum=0;
    for(int i=1;i<=n;i++)
    a[i]%=m,a[i]+=m,a[i]%=m,sum+=m-a[i];
    sort(a+1,a+1+n);
    int cnt=0;
    int ans=sum;
    for(int i=1;i<=n;i++){
        sum-=m-a[i];
        cnt+=a[i];
        ans=min(ans,max(sum,cnt));
    }
    cout<<ans<<'\n';
}
signed main(){
    int t=1;
    t=read();
    while(t--)solve();
    return 0;
}
inline int gcd(int a,int b){
    int flc=min(__builtin_ctz(a),__builtin_ctz(b)),tmp;
    b>>=__builtin_ctz(b);
    while(a){
        a>>=__builtin_ctz(a);
        tmp=b-a;
        if(a<b)b=a;
        a=abs(tmp);
    }
    return (b<<flc);
}
inline char get_char(bool op=1){
    if(op)return getchar();
    static char buf[1000000],*p1=buf,*p2=buf;
    return p1==p2&&(p2=(p1=buf)+fread(buf,1,1000000,stdin),p1==p2)?EOF:*p1++;
}
inline int read(){
    int sum=0,fish=1;
    char c=get_char();
    while((c<'0'||c>'9')&&c!='-')c=get_char();
    if(c=='-')fish=-1,c=get_char();
    while(c>='0'&&c<='9')sum=sum*10+(c-'0'),c=get_char();
    return sum*fish;
}
inline void print(int x){
    if(x<0)putchar('-'),x=-x;
    if(x<10)putchar(x+'0');
    else print(x/10),putchar(x%10+'0');
}
inline int qpow(int a,int b){
	int ans=1;
	while(b){
		if(b&1)ans=ans*a%mod;
        a=a*a%mod;
        b>>=1;
	}
	return ans;
}
//「——悲伤应该是一种特别的情感吧。我那时候就察觉到了，原来我确实是幸福的。在少了一个人，灿烂的光辉开始削弱之后，我才终于发现这件事。」

//「除此之外还有一点。我明白了幸福一旦出现裂痕，后续只会不断崩毁。就像是从指间滑落的细沙一样，即便握紧拳头也无法阻止。灿烂耀眼的只有过去，指间掌握住的是现在。所以，我对未来无法抱有任何期待——」

//「潘丽宝，你……」

//「我再说一遍，我并非想寻死。不过我也没有积极地抗拒死亡的意思。自己是否度过了美好的人生，唯有人生终结之际才能透过回想来判断。而我想度过美好的人生。」
```

---

### 题解 2：题解：AT_abc454_f [ABC454F] Make it Palindrome 2

- 作者：Debug618（UID 558147）
- 发布时间：2026-04-19 12:14
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/rsz0r4kz

**注：题目中的大写变量名在本文都是小写。**

---

### upd

2026/4/21 修正倒数第二段钦定后的变量名错误，感谢 @[yangbaich](/user/655632) 的提醒。

---

### 正文

这种操作和目标看着就很抽象，于是我们需要：

## 题意转化

### 初步转化

我们知道长度为 $n$ 的回文串 $a$ 满足 $a_i=a_{n-i+1}$，于是可以令 $b_i=(a_i-a_{n-i+1})\bmod m~(1\le i\le \lfloor\frac{n}{2}\rfloor)$，这样让 $a$ 成为一个回文串即让 $b$ 全为 $0$。

然后是对 $a$ 的区间操作，我们需要转化到 $b$ 上。发现任何对 $b$ 的 $\pm~1$ 操作都可以由在 $a$ 上的区间操作实现，因为构造 $b$ 时是 $a$ 的左半边减右半边，所以在 $a$ 右半边 $+~1$ 相当于在 $b$ 上 $-~1$。

然后问题就转化为：求让一个值域 $[0,m-1]$ 的数组，通过区间 $\pm~1$ 的操作在模 $m$ 意义下变成全 $0$ 的最小操作次数。

### 进一步

可以先思考这个问题的简单版，考虑对一个长度为 $k$ 的数组 $b$ 进行区间 $\pm~1$ 的操作，如何求让它变成全 $0$ 的最小操作次数。

因为是区间操作，可以将其映射到差分数组上，于是令 $d_i=b_i-b_{i-1}~(1\le i\le {k+1},b_0=b_{k+1}=0)$，对 $b_i\pm1~(l\le i\le r)$ 等价于对 $d_l\pm1$ 以及对 $d_{r+1}\mp1$，于是对于每个 $d$ 中 $>0$ 的数 $d_i$，我们都需要以这个位置为区间左端点，选择一个位置为区间右端点进行若干次操作，使得 $d_i=0$，对于 $d$ 中 $<0$ 的数同理。

由于操作一次是对 $d$ 的一个位置减，一个位置加，我们自然希望做减法的数 $>0$，做加法的数 $<0$。而恰好，$\sum\limits_{i=1}^{k+1}d_i=\sum\limits_{i=1}^{k+1}b_i-b_{i-1}=b_{k+1}-b_0=0$，于是对于 $d$ 中所有正数之和 $\mathrm{sum_+}$ 和所有负数之和 $\mathrm{sum_-}$，有 $\mathrm{sum_+}+\mathrm{sum_-}=0$，得到 $\mathrm{sum_+}=-\mathrm{sum_-}$，所以我们一定能找到一种方式，让每次对 $d$ 的修改一定是对 $<0$ 的数加、$>0$ 的数减，并且保证最后的结果一定能是 $d$ 全 $0$，总操作数为 $\mathrm{sum_+}=-\mathrm{sum_-}$。

然后将问题扩展到模 $m$ 意义下，相当于可以额外选择一些 $b_i$，对 $b_i\pm m$，等价于对一些 $d_i\pm m$ 并且对 $d_j\mp m$。我们钦定对 $d_i-m$，对 $d_j+m$，这时如果这样操作一次，对答案的贡献即为 $(m+\min(0,d_j))-\max(d_i,0)$，如果 $d_i\le0$ 或 $d_j\ge0$，这样做显然不优，于是贡献在 $d_i>0$ 且 $d_{j}<0$ 时可化简为 $m+d_j-d_i$。

然后就可以把 $d$ 里面 $<0$ 和 $>0$ 的数拎出来排个序，因为单调性，如果某个位置贡献 $<0$ 那么后面的一定都 $<0$。最后把贡献累加到 $\mathrm{sum_+}$ 上即可。

## Codes

::::info[Codes]

```cpp
#include <bits/stdc++.h>
using namespace std; 

int main () {
	
	// freopen("std.in", "r", stdin); 
	// freopen("std.out", "w", stdout); 
	
    ios::sync_with_stdio(false); 
    cin.tie(nullptr); 
	
	int t; 
	cin >> t; 
	while (t--) {
		int n, m, x; 
		cin >> n >> m; 
		vector<int> a((n >> 1) + 2), b, c; 
		for (int i = 1; i <= n; i++) {
			cin >> x; 
			if (i <= n >> 1) a[i] = x; 
			else if (i > n + 1 >> 1) {
				(a[n - i + 1] += m - x) %= m; // 构造 b 数组
			}
		}
		long long ans = 0; 
		for (int i = (n >> 1) + 1; i; i--) {
			a[i] -= a[i - 1]; // 差分，注意如果不新开一个数组要倒序，否则前面改的会影响到后面的
			if (a[i] < 0) c.emplace_back(a[i]); // 虽然这样 0 也会加进去，但是对答案没有影响
			else b.emplace_back(a[i]), ans += a[i]; // 统计 sum+
		}
		sort(b.begin(), b.end(), greater<>()); 
		sort(c.begin(), c.end()); // 排序，这里一个正一个倒方便算贡献
		int len = min(b.size(), c.size()); 
		for (int i = 0; i < len && m + c[i] < b[i]; i++) {
			ans += m + c[i] - b[i]; // 累加贡献
		}
		cout << ans << '\n'; 
	}
	return 0; 
}

```

::::

*完结撒花！*

---

### 题解 3：ABC454F

- 作者：stripe_python（UID 928879）
- 发布时间：2026-04-18 22:21
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/1nucklmx

宣一下[十二重铲雪法](https://www.luogu.com.cn/article/g8tpeakq)。如果你看过这篇文章的 6.8，那么应该是能秒掉这个题的。

令 $b_i=(a_{n-i+1}-a_i) \bmod m$，其中 $i \le n/2$，问题转化为将 $b$ 的一个子区间 $\pm 1$ 对 $m$ 取模，目标为 $b_i$ 全 $0$，最小化操作次数。

你可以直接把 P4846 的暴力做法搬过来解决这个题，但是我们有一些更简洁的做法：

套用铲雪题的通用做法，对 $b_i$ 做差分。令 $d_i=(b_i-b_{i+1}) \bmod m$，特别地 $b_{n/2+1}=0$。区间 $l, r$ 的操作就变为 $d_l \gets d_l+1,d_{r+1}\gets d_{r+1}-1$ 对 $m$ 取模。

然后把文章里 6.8 的提前决策思想搬过来，预先决策哪些正数减去 $m$。由于目标为差分数组之和为 $0$，事实上必须选择 $k=\frac{\sum d}{m}$ 个元素进行这个决策。

决策后的答案为 $\frac{1}{2} \sum |d_i|$，一次减 $m$ 对答案的贡献为 $m-2d_i$，所以选出最大的 $k$ 个减掉即可。将 $d_i$ 降序排序，则最后的答案

$$
\begin{aligned}
\frac{1}{2}\sum_{i=1}^{n/2+1} |d_i|&=\dfrac{1}{2} \left(\sum_{i=1}^k |m-d_i|+\sum_{i=k+1}^{n/2+1} |d_i|\right)\\
&=\dfrac{1}{2} \left(km-\sum_{i=1}^k |d_i|+\sum_{i=k+1}^{n/2+1} |d_i|\right)\\
&=\dfrac{1}{2} \left(\sum_{i=k+1}^{n/2+1} |d_i|+\sum_{i=k+1}^{n/2+1} |d_i|\right)\\
&=\sum_{i=k+1}^{n/2+1} d_i
\end{aligned}
$$

当然你推到第一步其实就够了。由于我赛时比较唐就推完了。复杂度 $O(n \log n)$。

```cpp line-numbers
#define int long long
const int N = 2e5 + 5;
int n, m, a[N], b[N], d[N];

void _main() {
    cin >> n >> m;
    for (int i = 1; i <= n; i++) cin >> a[i];
    for (int i = 1; i <= n / 2; i++) b[i] = ((a[n - i + 1] - a[i]) % m + m) % m;
    b[n / 2 + 1] = 0;
    for (int i = 1; i <= n / 2 + 1; i++) d[i] = ((b[i] - b[i - 1]) % m + m) % m;
    sort(d + 1, d + n / 2 + 2, greater<int>());
    int k = accumulate(d + 1, d + n / 2 + 2, 0LL) / m;
    cout << accumulate(d + k + 1, d + n / 2 + 2, 0LL) << '\n';
}
```

---

### 题解 4：题解：AT_abc454_f [ABC454F] Make it Palindrome 2

- 作者：zhaobingzheng1288（UID 1629902）
- 发布时间：2026-04-18 22:06
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/ue3wfrlb

# 问题理解

我们有数组 $A$，操作是：

- 选一个区间 $[l,r]$，把这一段全部 $+1 \pmod M$。

目标：让 $A$ 变成回文。

---
# 思路

## 目标转换

回文的要求就是：

$$A_{i}=A_{n-i+1}$$

所以我们只需要关心前一半。

令

$$K = \left \lfloor \frac{n}{2} \right \rfloor$$

定义：

$$B_{i} = (A_{i}-A_{n-i+1})\bmod M$$

那么我们的目标就变成了，让 $B$ 数组变成：

$$B_1=B_2=B_3=\dots=B_{K-1}=B_{K}=0$$

## 操作转换

原操作：对 $[l,r]$ 全部 $+1$。

看它对一对 $(i,N+1-i)$ 的影响：

- 两个都在区间，则 $B_i$ 不变；
- 都不在区间，则 $B_i$ 不变；
- 只有左边在，则 $B_i+1$；
- 只有右边在，则 $B_i-1$。

所以我们可以进一步发现：

当我们选择原数组中的区间 $[l,r]$ 时，
在 $B$ 数组中，所有满足“只有一侧被包含”的位置 $i$ 会形成一个连续区间。

因此，这个操作在 $B$ 上等价为：

- 对某个连续区间整体 $+1$ 或 $-1$。

因此原问题等价转化为：

- 给数组 $B$，每次可以选一个区间 $+1$ 或 $-1$

问：最少多少次变成全 $0$？

## 问题和差分转化

我们定义：$X_i$ 为最终我们给 $B_i$ 加的总变化量

要求：

$$X_i+B_i\equiv 0 \pmod M$$

即：

$$X_i\equiv -B_i \pmod M$$

### 构造差分数组

设：

- $X_0=0$
- $X_{K+1}=0$

定义：

$$D_i = X_i-X_{i-1}$$

那么我们一次操作所对应的区间 $[l,r]+1$ 就变为了：

- $D_l+1$
- $D_{r+1}-1$

由于我们要求最终 $X_i$ 全为 $0$，

而 $D_i = X_i - X_{i-1}$，

因此等价于让所有 $D_i = 0$。

那么我们的目标就变成了让 $D$ 数组变为：

$$D_1 = D_2=D_3=\dots=D_{K}=0$$

及最小操作数为：

$$\frac{\sum|D_i|}{2}$$

### 确定 $D_i$ 的取值

由：

$$X_i\equiv -B_i \pmod M$$

可推：

$$D_i=X_i-X_{i-1}\equiv[-B_i-(-B_{i-1})]=(B_{i-1}-B_i)\bmod M$$

定义：

$$R_i = (B_{i-1}-B_i)\bmod M$$

其中：

- $B_0=0$
- $B_{K+1}=0$

所以共有 $K+1$ 个 $R_i$。

**注意：这里的 $R$ 是直接等于 $(B_{i-1}-B_i)\bmod M$ 而上面的 $D$ 是模 $M$ 情况下同余**。

所以每个 $D_i$ 都有两个选择，分别为 $R_i$ 或 $R_i-M$，

而因为 $R_i = (B_{i-1}-B_i)\bmod M$ 从而得到 $1 \le R_i < M$ 那么 $R_i-M<0$ 变为了负数。

我们的目标是让 $\frac{\sum|D_i|}{2}$ 最小，也就是 $\sum|D_i|$ 最小。

## 转化为选择问题

设：

$$S=\sum R_i$$

**先看当前总和**

当前如果全不选，那么：

$$D_i=R_i$$

总和就为：

$$\sum D_i = S = R_1 + R_2 + ... + R_{K+1} > 0$$

**但我们必须满足：**

$$\sum D_i = 0$$

并且让 $\sum |D_i|$ 尽量小。

**注意：这里的 $D_i$ 一个加绝对值一个不加，上述的第一个式子可以根据 $D_i$ 的定义推出来是必然成立的**。

那么我们为了使 $\sum D_i$ 变小，那么我们就要使一些 $D_i = R_i$ 变成 $D_i = R_i-M$ 减小总和达到 $0$。

假设我们选了 $q$ 个 $D_i=R_i$ 变成 $D_i = R_i-M$ 使得 $\sum D_i = 0$ 那么我们能列出一个等式：

$$S - q\times M = 0$$

变形得：

$$
\begin{array}{}
S = qM\\
q = \frac{S}{M}\\
\end{array}
$$

所以要选 $q$ 个 $D_i = R_i$ 变成 $D_i = R_i-M$。

那么接下来问题就变成了，选择 $q$ 个 $D_i = R_i$ 变成 $D_i = R_i-M$，使得 $\sum |D_i|$ 最小。

我们看变化后的 $D_i = R_i-M$ 因为 $R_i-M<0$ 所以 $|D_i| = |R_i-M| = M-R_i$ 也就是我们选择 $q$ 个 $D_i = R_i$ 变成 $D_i = R_i-M$，变化量是：

$$(M-R_i)-R_i = M - 2R_i$$

我们定义 $sum$ 为所有变化所有 $D_i$ 所对应的 $R_i$ 的总和，所以公式就变成了：

$$\sum |D_i| = \sum D_i + qM - 2sum = S + qM - 2sum$$

那么最终答案就是

$$
\begin{aligned}{}
\frac{\sum |D_i|}{2} 
=& \frac{S + qM - 2sum}{2} \\
=& \frac{S + S - 2sum}{2} \\
=& \frac{2S - 2sum}{2} \\
=& S - sum \\
\end{aligned}
$$

我们要求最小化 $\frac{\sum |D_i|}{2}$ 也就是最小化 $S-sum$。那么就是最大化 $sum$，也就是最大化所有 $D_i$ 所对应的 $R_i$ 的总和，那么我们对 $R$ 序列从大到小排序，选前 $q$ 个就行了。

# 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int N = 2e5+5;
int a[N],b[N];
signed main(){
	int T;
	cin >> T;
	while(T--){
		int n;
		int m;
		cin >> n >> m;
		for(int i = 0;i<n;i++) cin >> a[i];
		int k = n/2;
		for(int i = 0;i<k;i++){
			int v = (a[i]-a[n-1-i])%m;
			if(v<0) v+=m;
			b[i] = v;
		}
		vector<int> r;
		int p = 0;
		for(int i = 0;i<k;i++){
			int v = (p-b[i])%m;
			if(v<0) v+=m;
			r.push_back(v);
			p = b[i];
		}
		r.push_back(p);
		int s = 0;
		for(int x:r) s += x;
		int q = s/m;
		sort(r.begin(),r.end(),greater<int>());
		int rm = 0;
		for(int i = 0;i<q;i++) rm+=r[i];
		cout << s-rm << "\n";
	}
	return 0;
}
```

**时间复杂度**：

- 处理 $B$ 和 $R$ 数组为 $O(n)$
- 排序 $R$ 为 $O(n\log n)$

总时间复杂度为 $O(n\log n)$。

---

本人第二篇题解记 QWQ。

---

### 题解 5：题解：AT_abc454_f [ABC454F] Make it Palindrome 2

- 作者：jhgfds_（UID 1024004）
- 发布时间：2026-04-21 20:00
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/y7prj5pv

注意到回文等价于 $a_i-a_{n-i+1}=0(i=1,2,3,\cdots,\lfloor\frac{n}{2}\rfloor)$。

不妨令 $b_i=a_i-a_{n-i+1}$，现在要对 $b$ 做区间加一（对原序列的前半段加一）和区间减一（对原序列的后半段加一）的操作使每一项都是零。

不妨对 $b$ 做差分，记 $c_i=b_i-b_{i-1}$，现在要做的是每次选两个数，一个加一，一个减一，让 $c$ 的每项都是零。

为了最小化操作数，我们显然不会对一个位置既加又减。记 $u_i$ 为对 $c_i$ 进行加操作使其合法的最小次数，$d_i$ 为对 $c_i$ 进行减操作使其合法的最小次数。现在要将 $S=\{1,2,3,\cdots,\lfloor\frac{n}{2}\rfloor\}$ 划分成两个集合 $S_1,S_2$（即选择两个集合 $S_1,S_2$，使 $S_1\cap S_2=\emptyset,S_1\cup S_2=S$），记最小化 $\max(\displaystyle\sum_{i\in S_1}d_i,\sum_{i\in S_2}u_i)$。

考虑贪心，强制 $\displaystyle\sum_{i\in S_1}d_i<\sum_{i\in S_2}u_i$，即 $\displaystyle0<\sum_{i\in S_2}u_i-\sum_{i\in S_1}d_i$，之后把 $u,d$ 交换再做一遍就好了。先把 $u$ 全选上，考虑把 $x\in S_2$ 放到 $S_1$ 有什么影响：$\displaystyle\sum_{i\in S_2}u_i$ 减少 $u_x$，$\displaystyle\sum_{i\in S_1}d_i$ 增加 $d_x$，即 $\displaystyle\sum_{i\in S_2}u_i-\sum_{i\in S_1}d_i$ 减少 $u_x+d_x=M$。也就是把最大的 $\displaystyle\left\lfloor\frac{\displaystyle\sum_{i\in S_2}u_i}{M}\right\rfloor$ 个 $u_i$ 改成 $d_i$ 即可。

### code：

```cpp
#include<bits/extc++.h>
#define int long long
#define y0 jp8akioi
#define y1 jbhakioi
#define yn baka24akioi
using namespace std;
inline void read(int &x){
    x=0;char c=getchar();bool neg=0;
    for(;!isdigit(c);c=getchar())neg=(c=='-');
    for(;isdigit(c);c=getchar())x=(x<<1)+(x<<3)+(c^48);
    if(neg)x=-x;
}
inline void read(string &x){
    x="";char c=getchar();
    for(;isspace(c);c=getchar());
    for(;!isspace(c)&&c!=EOF;c=getchar())x+=c;
}
inline void read(char &x){
    x=getchar();
    while(isspace(x))x=getchar();
}
template<typename... T>
inline void read(T&... x){
    (read(x),...);
}
int n,m,a[200005],b[200005];
int calc(){
    int res=0;
    for(int i=1;i<=n;i++)res+=b[i];
    int v=res/m;
    priority_queue<int>q;
    for(int i=1;i<=n;i++)q.push(b[i]);
    while(v--)res-=q.top(),q.pop();
    return res;
}
void slv(){
    read(n,m);
    for(int i=1;i<=n;i++)read(a[i]);
    for(int i=1;i<=n/2;i++)a[i]-=a[n-i+1];
    n/=2;
    for(int i=n;i>=1;i--)a[i]-=a[i-1];
    for(int i=1;i<=n;i++)((a[i]%=m)+=m)%=m,b[i]=m-a[i];
    int ans=calc();
    for(int i=1;i<=n;i++)swap(a[i],b[i]);
    ans=min(ans,calc());
    cout<<ans<<endl;
}
signed main(){
    int T;read(T);while(T--)
    slv();
    return 0;
}
```

---

### 题解 6：题解：AT_abc454_f [ABC454F] Make it Palindrome 2

- 作者：dami826（UID 524091）
- 发布时间：2026-04-19 19:30
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/fr52d6uh

前面忘了，总之赛时最后一步贪心想错了。

看到区间加操作，首先考虑转化成差分数组。

我们令 $D_i=(A_{i+1}-A_i) \bmod m$，此时操作是对于 $i<j$，令 $D_i \leftarrow (D_i+1) \bmod m$，$D_j \leftarrow (D_j-1) \bmod m$（或者只做其中一个），目标是做到 $\forall i \in [1,n],(D_i+D_{n-i})\bmod m=0$。

考虑对于每一对 $D_i$ 和 $D_{n-i}$，令 $s=(D_i+D_{n-i})\bmod m$，它们要么是加上 $m-s$，要么是减去 $s$，（$n$ 是偶数时 $D_{\frac{n}{2}}$ 要特判）那么我们就有了若干个要加或要减的需求，这里直接默认选更小的那个是错的，因为可能选大的那个反而可以更优的配对加减需求，那么我们考虑如何配对（可以忽略操作中 $i<j$ 的限制，因为我们可以自由安排在 $i$ 还是 $n-i$ 操作，效果一样），直接按照 $s$ 对所有需求排序，显然选择减的是一个前缀，选择加的是一个后缀，直接枚举每个前后缀取最小值即可。

时间复杂度 $O(n \log n)$，瓶颈在排序。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int t,n,m,s[200010],ss[200010];
vector<int> v,v2;
signed main(){
	scanf("%lld",&t);
	while(t--){
		v.clear();
		scanf("%lld %lld",&n,&m);
		for(int i=1;i<=n;i++){
			scanf("%lld",&s[i]);
		}
		for(int i=1;i<n;i++){
			ss[i]=(s[i+1]-s[i]+m)%m;
		}
		for(int i=1;i*2<n;i++){
			v.emplace_back((ss[i]+ss[n-i])%m);
		}
		if(n%2==0){
			v.emplace_back(ss[n/2]);
		}
		if(v.empty()){
			printf("0\n");
			continue;
		}
		sort(v.begin(),v.end());
		v2.resize(v.size());
		for(int i=(int)v2.size()-1;i>=0;i--){
			v2[i]=m-v[i];
		}
		for(int i=1;i<v.size();i++){
			v[i]+=v[i-1];
		}
		for(int i=(int)v2.size()-2;i>=0;i--){
			v2[i]+=v2[i+1];
		}
		int ans=min(v.back(),v2[0]);
		for(int i=0;i<(int)v.size()-1;i++){
			ans=min(ans,max(v[i],v2[i+1]));
		}
		printf("%lld\n",ans);
	}
	return 0;
}
```

---

### 题解 7：题解：AT_abc454_f [ABC454F] Make it Palindrome 2

- 作者：_Weslie_（UID 511959）
- 发布时间：2026-04-21 17:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vybd4s1b

上一份题解还是在五个月前。

## Solution to AT_abc454_f

挺好的题。

我看到这个题的第一思路是一个类似于 [P5019 [NOIP 2018 提高组] 铺设道路](https://www.luogu.com.cn/problem/P5019) 的东西。但是很容易发现：因为这个题凹陷的大小可能是负的，所以这玩意显然没法做。

然后我们就需要用到一个思想：差值法。这就比如：我们要求数组中 $a_i=b_i$，等效的转化条件是 $a_i-b_i=0$。这个题如何应用呢？就是 $a_i-a_{n-i+1}=0$（$n-i+1$ 为其对称点）。

我们考虑记录 $b_i=(a_i-a_{n-i+1})\bmod m$。那么我们可以看出来，$b$ 的长度变为 $\lfloor\dfrac{n}{2}\rfloor$，因为如果长度是奇数的话，最中间的位置一定是回文的。

这样 $b_i$ 就是把 $a_{n-i+1}$ 单纯凭借加法变为两位置相等的操作次数。例如：$n=2$ 时（$m=10$），$a_1=1$，$a_2=9$，那么 $b_1=(-8+10)\bmod 10=2$，意味着我们需要把 $9$ 加 $2$ 次。

然后我们得到一个 $b$ 数组。接下来我们考虑三种操作。

设 $d=\dfrac{n}{2}$ 为序列中点，操作在 $a$ 数组上是 $[l,r]$。

- $r\le d$：此时整个 $[l,r]$ 区间内，$b_i$ 的值都加 $1$。
- $l\le d\le r$：这时我们发现这个操作没有意义。

![](https://cdn.luogu.com.cn/upload/image_hosting/t5bepc59.png)

我们发现这个标蓝的区间全被加 $1$，对回文没有任何影响。

- $d\le l$：和 $r\le d$ 类似，整个区间内 $b_{n-i+1}$ 减 $1$。

所以我们现在把问题转化为了：

> 给定一个序列 $b$，选择一个区间 $[l,r]$ 加 $1$ 或减 $1$，求最小操作次数。

我们解决这个问题，容易想到差分法。记 $g=\lfloor\dfrac{n}{2}\rfloor$。我们设 $c_i=b_i-b_{i-1}$（钦定 $b_0=b_{g+1}=0$）。那么区间加法 $[l,r]$ 就变为了 $c_l\leftarrow c_l+1$，$c_{r+1}\leftarrow c_{r+1}-1$。

这个问题很经典，考虑贪心使得答案最小。具体来说，对 $c$ 从小到大排序，然后枚举断点 $k$，使得 $[1,k]$ 区间内全部用减法，$[k,g]$ 区间内全部用加法解决。那么此时答案就是

$$\max(\sum_{i=1}^k c_i,\sum_{i=k+1}^n(m-c_i))$$

对这个东西取最小就是答案。

## Code

```
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const int N=400005;
ll a[N],b[N],c[N],pres[N],sufs[N];
int n,m;
void solve(){
	cin>>n>>m;
	pres[0]=sufs[0]=pres[n+1]=sufs[n+1]=0;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		b[i]=0;c[i]=0;pres[i]=0;sufs[i]=0;
	}
	for(int i=1;i<=n/2;i++){
		b[i]=(a[i]-a[n-i+1]+m)%m;
	}
	for(int i=1;i<=n/2+1;i++){
		c[i]=b[i]-b[i-1];
		c[i]=(c[i]+m)%m;
	}
	n=n/2+1;
	
	sort(c+1,c+n+1);
	for(int i=1;i<=n;i++)pres[i]=pres[i-1]+c[i];
	for(int i=n;i>=1;i--)sufs[i]=sufs[i+1]+m-c[i];
	ll ans=0x3f3f3f3f3f3f3f3f;
	for(int i=0;i<=n;i++){
		ans=min(max(pres[i],sufs[i+1]),ans);
	}
	cout<<ans<<'\n';
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	int T;cin>>T;
	while(T--)solve();
}
```

---

### 题解 8：题解：AT_abc454_f [ABC454F] Make it Palindrome 2

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-04-20 13:38
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/91fri546

这题比 E 良心多了，可是正赛把时间都放在 E 上面了，惨痛掉大分。

## 题意简述

给你一个序列 $\{a_n\}$，每次可以选择一段区间全部加 $1$ 或减 $1$。问最少经过多少次操作，能将这个序列在模 $m$ 意义下变为一个回文序列。 

## 等价变形

设 $b_i$ 表示左半边的 $a_i$ 要加多少能变成右半边的 $a_{n+1-i}$，初始显然有 $b_i = (a_i - a_{n+1-i}) \bmod m$（其中 $1 \le i \le \lfloor \frac{n}{2} \rfloor$）。在 $\{a_n\}$ 中做区间加或减时，我们可以发现，中间因为对称而重叠的部分抵消掉了，所以等价于在 $\{b_{\lfloor \frac{n}{2} \rfloor}\}$ 做区间加或减。最终目标为 $\forall i \in [1,\lfloor \frac{n}{2} \rfloor]$，$b_i \equiv 0 \pmod m$。

为了方便区间加减，对 $\{b_{\lfloor \frac{n}{2} \rfloor}\}$ 做差分取模 $m$，记为序列 $\{c_{\lfloor \frac{n}{2} \rfloor+1}\}$。只需要在 $\{c_{\lfloor \frac{n}{2} \rfloor+1}\}$ 每次选取两个点，一个加 $1$，一个减 $1$，最终模 $m$ 全 $0$。

## 解法

首先，一个数要么一直加，要么一直减，否则显然会造成浪费。其次，一个数加（或减）的次数不能超过 $m$。这个不难理解：如果它原本加了 $x$ 次（$x < m$），现在多加了 $m$ 次。为了减掉这 $m$ 次，就必定有另一个数 $y$ 多减了 $m$ 次。而减少的次数最多 $y - (m - y) \le m$，并不是一个更优解。对于减同理。

故一个数要么一直减到 $0$，要么一直加到 $m$ 然后取模变成 $0$。

由于一加一减和不变，我们设 $cnt$ 表示要加到 $m$ 的数的个数，那么一定有 $cnt \times m= \sum_{i=1}^{\lfloor \frac{n}{2} \rfloor + 1} c_i$。根据贪心的原理，选最大的 $cnt$ 个数加到 $m$，这一部分需要增加的就是最终答案。

时间复杂度来源于排序的 $O(n \log n)$，空间复杂度 $O(n)$。

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
using ll = long long;
int t,n;
ll m;
ll a[200007];
ll dif[100007];
ll cnt,ans;
signed main()
{
	cin.tie(nullptr);
	cout.tie(nullptr);
	ios::sync_with_stdio(false);
	cin>>t;
	while(t--)
	{
		cin>>n>>m;
		for(int i=1;i<=n;i++)
			cin>>a[i];
		for(int i=1;i<=(n>>1);i++)
			dif[i] = (a[i] - a[n+1-i] + m) % m;
		dif[(n>>1)+1] = 0;//注意初始化
		for(int i=(n>>1)+1;i>=1;i--)
			dif[i] = (dif[i] - dif[i-1] + m) % m;
		sort(dif+1,dif+(n>>1)+2);
		cnt = ans = 0;
		for(int i=1;i<=(n>>1)+1;i++)//求加到 m 的个数
			cnt += dif[i];
		cnt /= m;
		for(int i=(n>>1)-cnt+2;i<=(n>>1)+1;i++)//取最大的 cnt 个
			ans += m - dif[i];
		cout<<ans<<'\n';
	}
}
```

---

