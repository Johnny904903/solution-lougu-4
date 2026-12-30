# AT_abc480_e [ABC480E] Product-Bounded Arithmetic Sequences

- 难度：提高+/省选−（difficulty=4）
- 标签：数学, 二分, 枚举
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc480_e

## 题目描述

一个正整数序列 $A = (A_1, \dots, A_{|A|})$ 被称为**好序列**，如果它满足以下所有条件：

- $|A| \geq 3$。
- $A$ 是等差数列，即对所有 $1 \leq i \leq |A| - 1$，有 $A_{i+1} - A_i = A_2 - A_1$。
- $A_2 - A_1 > 0$。

请你计算，所有满足所有元素乘积不超过 $N$ 的好序列的数量。

可以证明，在本题约束下，答案不会超过 $10^{18}$。

## 输入格式

输入通过标准输入按以下格式给出：

> $N$

## 输出格式

输出满足条件的好序列的数量。

## 样例

### 样例输入 #1

```text
120
```

### 样例输出 #1

```text
18
```

### 样例输入 #2

```text
1000000000000000000
```

### 样例输出 #2

```text
1051148114007
```

## 提示

### 样例解释 1

有 $4$ 个元素乘积不超过 $24$ 的好序列：$(1,2,3), (1,2,3,4), (1,3,5), (2,3,4)$。

### 约束条件

- $1 \leq N \leq 10^{18}$。
- $N$ 是一个整数。

由 ChatGPT 5 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解：AT_abc480_e [ABC480E] Product-Bounded Arithmetic Sequences

- 作者：ysw_2029（UID 1695715）
- 发布时间：2026-10-19 07:13
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/8hrwi3kw

被 C 硬控 $30$ 分钟的我愤怒了，直接 $3$ 分钟写完 D、$4$ 分钟写完 E。

---

想要确定一个等差数列，只需要确定以下三个量即可：

1. 首项。
2. 公差。
3. 项数。

由于项数至少为 $3$，而积最多为 $10^{18}$，故首项最大为 $^3\sqrt{10^{18}}=10^6$。而我们注意到项数也是很少的，只有 $\log$ 级别，因此我们可以枚举首项和项数。

在确定首项和项数后，我们发现合法答案的公差是具有单调性的，所以可以二分确定公差。而计算一个等差数列的积就直接暴力计算即可。

理论时间复杂度为 $O(^3\sqrt n\log^3n)$，但常数极小，并且可以加一大堆剪枝，能直接冲过 AT 神机。

:::success[AC code]

```
#include<bits/stdc++.h>
#define int __int128
using namespace std;
long long n,ans;
inline bool check(int st,int x,int len)
{
	int s=1;
	for(int i=st,j=1;j<=len;i+=x,j++)
	{
		s*=i;
		if(s>n)return 0;
	}
	return 1;
}
signed main()
{
	cin>>n;
	for(int i=1;i<=1000000;i++)//枚举首项
		for(int j=3,s=i*(i+1)*(i+2);s<=n;s*=i+j,j++)//枚举项数
		{
			int l=1,r=1000000000,mid=0,ss=0;
			while(l<=r)
			{
				mid=(l+r)>>1;
				if(check(i,mid,j))ss=mid,l=mid+1;
				else r=mid-1;
			}//二分公差
			ans+=ss;
		}
	cout<<ans;
	return 0;
}
```

:::

---

### 题解 2：题解：ABC480E - Product-Bounded Arithmetic Sequences

- 作者：GZXUEXUE（UID 1047598）
- 发布时间：2026-10-18 15:51
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/3c332fvy

### 写在前面

猎奇时间复杂度警告：$O(\sum\limits_{k=3}^{19}{N^{\frac{1}{k}}k\log N})$。

### 简要题意

找长度 $\ge 3$ 的积小于 $N$ 的全是正整数的单调上升等差数列的个数。

### 说明

下文中如无特殊说明 $a$ 指首项，$d$ 指公差，$k$ 指长度。

### 提示

建议先看提示，独立思考一会儿再看下面的题解哦！

:::info[提示 1]{open}
最小的满足条件的等差数列为 $a = 1, d = 1$，它的积为 $k!$，又因为 $N \le 10^{18}$，因此 $3 \le k \le 19$。
:::

:::info[提示 2]
固定 $k$，枚举 $a$ 和 $d$ 中较小的一个。
:::

### 题解

最小的满足条件的等差数列为 $a = 1, d = 1$，它的积为 $k!$，又因为 $N \le 10^{18}$，因此 $3 \le k \le 19$。

考虑对一个固定长度 $k$，$a \le \lfloor N^{\frac{1}{k}}\rfloor$ **或** $d \le \lfloor N^{\frac{1}{k}}\rfloor$ 其中一个一定成立。

:::info[证明]
使用反证法，记 $x = \lfloor N^{\frac{1}{k}}\rfloor$。

若 $a > x$ 且 $d > x$，则积为 $\prod\limits_{i=0}^{k-1}{(a + id)} \ge ad^{k-1} \ge (x+1)(x+1)^{k-1} = (x+1)^k > N$，这与题意不符。

因此 $a \le x$ 或 $d \le x$，即 $a \le \lfloor N^{\frac{1}{k}}\rfloor$ 或 $d \le \lfloor N^{\frac{1}{k}}\rfloor$ 其中一个一定成立。
:::

因此我们考虑分类枚举，即分别按 $a \le \lfloor N^{\frac{1}{k}}\rfloor$ 和 $d \le \lfloor N^{\frac{1}{k}}\rfloor$ 枚举。枚举时，我们二分出最大的满足条件的 $a$ 或 $d$ 即可。

时间复杂度大概 $O(\sum\limits_{k=3}^{19}{N^{\frac{1}{k}}k\log N})$，可以通过。

:::success[赛时代码]

注意使用 `__int128`。

```cpp line-numbers
# include <algorithm>
# include <iostream>
# include <cstring>
# include <bitset>
# include <vector>
# include <queue>
# include <cmath>
# include <map>
# define iL inline
# define ll long long
using namespace std;
const int N = 2e5 + 5;
int idx; ll n,fac[25] = {1};
iL bool check(ll a,ll d,int len){
	__int128 qvq = 1;
	for (int i = 0;i < len;i++){
		qvq *= a + (__int128)i * d;
		if (qvq > n) return 0;
	}return 1;
}iL void solve(){
	cin >> n;
	for (;fac[idx] <= n;idx++)
		fac[idx + 1] = fac[idx] * (idx + 1);
	ll anss = 0;
	for (int len = 3;len <= idx;len++){
		// floor(n^(1/len))
		ll qwq = 1;
		while (1){
			__int128 qvq = 1;
			bool qaq = 0;
			for (int i = 0;i < len;i++){
				qvq *= (qwq + 1);
				if (qvq > n){
					qaq = 1;
					break;
				}
			}if (qaq) break;
			qwq++;
		}for (ll d = 1;d <= qwq;d++){
			if (!check(1,d,len)) continue;
			ll l = 1,r = qwq,ans = 0;
			while (l <= r){
				ll mid = l + ((r - l) >> 1ll);
				if (check(mid,d,len))
					l = mid + 1,ans = mid;
				else
					r = mid - 1;
			}anss += ans;
		}for (ll a = 1;a <= qwq;a++){
			if (!check(a,qwq + 1,len)) continue;
			ll l = qwq + 1,r = min((ll)pow(n * (long double)1.00 / a,1.0 / (len - 1)),n),ans = qwq;
			while (l <= r){
				ll mid = l + ((r - l) >> 1ll);
				if (check(a,mid,len))
					l = mid + 1,ans = mid;
				else
					r = mid - 1;
			}anss += ans - qwq;
		}
	}cout << anss;
}int main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	solve();
}
```
:::

---

### 题解 3：题解：AT_abc480_e [ABC480E] Product-Bounded Arithmetic Sequences

- 作者：musicalgust（UID 1057599）
- 发布时间：2026-10-19 14:22
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/bulcbhte

## 题意
求所有元素的乘积至多为 $N$ 的**等差数列**的个数。（且要求 $d>0$，$a_1>0$，$len\ge 3$）。

## 思路

这里，我们假设首项为 $a_1$，那么乘积 $P=a_1(a_1+d)(a_1+2d)\cdots(a_1+(len-1)d)$。

由于数列长度为 $len$ 时，乘积至少为 $len!$，且 $20!>10^{18}$，故 $len\le 19$。同时，题目要求 $len\ge 3$，$d>0$，$P\le N$，所以数列每一项均不小于首项 $a_1$，所以 $a_1^k\le P\le N$，即 $a_1\le N^{1/k}$，那么在长度最小的情况下，$a_1\le \sqrt[3]{N}\le \sqrt[3]{10^{18}}\le 10^6$。

那么这道题就简单了，我们考虑枚举 $len$，$a_1$，因为对于一组固定的 $len$，$a_1$，$d$ 越大，$P$ 越大，越难满足条件，所以 $d$ 是具有单调性的，可以二分，那么由于 $len\le 19$，所以 $check$ 只需正常跑一遍即可。**注意**，这里在 $check$ 的时候，如果已经 $> N$，就应提前结束，否则可能溢出。

## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;

#define int long long
#define pb push_back
#define huanhang printf("\n")

int up_div(int x,int y){return (x+y-1)/y;}
const int N=1e6+5,inf=0x3f3f3f3f3f3f3f3f;
int n,cnt;
bool check(int a1,int d,int len)
{
    __int128 ans=1;
    for(int i=1;i<=len;i++)
    {
        ans*=a1;a1+=d;
        if(ans>n) return 0;//防止溢出
    }
    return ans<=n;
}
signed main()
{
    cin>>n;
    for(int len=3;len<=19;len++)//长度
    {   
        for(int a1=1;a1<=1e6;a1++)//首项
        {
            if(!check(a1,1,len)) break; // 如果公差为 1 都不满足，说明当前 a1 过大，后续更不可能满足，直接跳出
            int l=1,r=1e9,ans=1;
            while(l<=r)
            {
                int mid=(l+r)/2;
                if(check(a1,mid,len))
                {
                    ans=mid;
                    l=mid+1;
                }
                else
                {
                    r=mid-1;
                }
            }
            cnt+=ans;//有几个符合条件的公差就是有几个答案
        }
    }
    cout<<cnt<<'\n';
    return 0;
}
```
## 复杂度证明
外层枚举长度 $k \in [3, 19]$，内层枚举首项 $a_1 \le N^{1/k}$，每次二分公差 $d$，每次 `check` 需要 $O(k)$ 的时间。

总时间复杂度为：
$O\left(\log N\sum_{k=3}^{19}kN^{1/k}\right)$
由于 $k=3$时的 $N^{1/3}$占主导，所以时间复杂度为：$O(N^{1/3}\log N)$。

---

### 题解 4：题解：AT_abc480_e [ABC480E] Product-Bounded Arithmetic Sequences

- 作者：manboo（UID 1276888）
- 发布时间：2026-10-19 07:42
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/cbxz72dq

根据小学知识，通过首项 $x$、项数 $len$、公差 $d$ 这三个参数，可以唯一确定一个等差数列，而每个等差数列也有唯一的三个参数。下面仅从三个参数考虑。

等差数列项数最多时首项最小、公差最小，此处首项、公差皆为 $1$，故其可表示为 $1, 2, \dots, len$，其乘积为 $len!$，由于 $len! \le n$ 的必要条件为 $len < 20$，故等差数列的项数小于 $20$。

等差数列首项最大时项数最少、公差最小，此处项数为 $3$，公差为 $1$，故其可表示为 $x, x + 1, x + 2$，其乘积 $y = x \cdot (x + 1) \cdot (x + 1) > x^3$，由于 $y \le n$ 的必要条件为 $x^3 \le n$，故等差数列的首项 $\le \sqrt[3]n$，也就是说不会超过 $10^6$。

确定首项 $x$ 与项数 $len$ 时，可将公差为 $d$ 的等差数列表示为 $x, x + d, x + 2d, \dots, x + (len - 1) \cdot d$，设 $y(d)$ 表示公差为 $d$ 时的乘积，显然 $y(d)$ 随 $d$ 单调递增，因此可以二分得到最大的 $d$ 满足 $y(d) \le n$。

因此，我们有了一个暴力的思路：枚举首项 $x$ 满足 $x \cdot (x+1) \cdot (x+2) \le n$，枚举项数 $len$ 满足 $3 \le len < 20$，在 $[1, n]$ 上二分 $d$ 得到最大的满足 $y(d) \le n$ 的 $d$，对答案贡献 $d$（因为 $[1, d]$ 之间的公差都合法）。当然 $y(d)$ 也是暴力算。

这样的时间复杂度是 $O(L^2 \cdot \sqrt[3]n \log n)$ 的，其中 $L = 20$ 表示 $len$ 的上界，虽然跑不满，但是本地测试 $n = 10^{18}$ 跑的巨慢，需要优化。

$x$ 肯定入手不了，但是 $len$ 似乎没有必要全都枚举一遍，若枚举到当前 $len$ 时，有 $y(1) > n$，那么当前 $len$ 二分必然得到 $d = 0$，之后的 $len$ 亦是如此，就可以直接退出循环。二分 $d$ 的上界也可以优化，由于 $d^{len - 1} < y(d) \le n$，故 $d < n^{\frac{1}{len - 1}}$，设其为上界。检测 $y(d) \le n$ 可以在中途计算时直接判断当前结果是否 $\le n$，不满足直接返回假。本地测试 $n = 10^{18}$ 快到飞起。

此外，注意乘法结果会很大，可以转化成除法，即 $a \cdot b \le c$ 转化为 $a \le c \div d$，这里 $\div$ 表示整数除法。

```cpp
#define int long long
int n, ans;
inline bool check(int x, int len, int d){
	int res = 1;
	for(int k = 0; k < len; k++){
		if(res <= n / (x + k * d)) res *= (x + k * d);
		else return false;
	}
	return true;
}
signed main(){
	n = read();
	for(int x = 1; x * (x + 1) <= n / (x + 2); x++)
		for(int len = 3; len < 20; len++){
			if(!check(x, len, 1)) break;
			int l = 1, r = pow(n, 1.0 / (len - 1));
			while(l < r){
				int mid = (l + r + 1) >> 1;
				if(check(x, len, mid)) l = mid;
				else r = mid - 1;
			}
			if(check(x, len, l)) ans += l;
		}
	print(ans);
	return 0;
}
```

---

### 题解 5：ABC480E ！？差差？！

- 作者：hlw7902（UID 970712）
- 发布时间：2026-10-19 08:42
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ldxhwhzy

### 题意
给定一个 $N$，求出有多少个长度 $\ge 3$，公差 $\ge 1$ 的等差数列 $A$，满足 $\prod{A_i}\le N$。
### 分析
设 $M=|A|$。

注意到 $20!\ge N$，所以 $3\le M\le 19$。考虑枚举 $M$ 与 $A_1$，二分出公差。我们发现  $A_1=10^6,M=3$ 时 $\prod{A_i}\ge N$，所以 $A_1$ 只用枚举到 $10^6$。

但是对于每个 $M$ 都枚举到 $10^6$ 会 T。所以，对于每个 $M$，假如当前枚举的 $A_1$ 没有符合要求的序列，就可以停止枚举。这是一个很有效的剪枝。

### 时间复杂度
理论复杂度为 $\Omicron(\sqrt[3]{N}\log N)$，但是加上剪枝之后常数极小。实测 AT 机子只跑了 187 ms。

注意可能要开 `__int128` 来判越界。

[AC Submission](https://atcoder.jp/contests/abc480/submissions/80140075)

---

### 题解 6：题解：AT_abc480_e [ABC480E] Product-Bounded Arithmetic Sequences

- 作者：Hkb150429_1（UID 432226）
- 发布时间：2026-10-19 07:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/r3f7kmna

## 题意

有一个好数组，好数组的形式是等差数列，我们要算有多少个等差数列每一项之积小于等于 $N$。

## 思路

设 $Len$ 为数组长度，首项 $a$，公差 $d$。

我们发现，$a$ 在数组 $Len$ 大于 $3$ 的时候是可以枚举的，（约枚举一万个），只需要判断 $a^4 \le n$ 即可，当 $a^4$ 大于 $N$，则整个式子必然大于 $N$。（因为 $a$ 是首项）

然后，使用倍增查找二分查找的右上界，接着我们可以对固定的 $a$，二分查找最大的公差 $d$，使得当 $Len$ 为 $4$ 时，原式小于 $N$。（底线，不然当 $Len$ 更大，就更大超过 $N$ 了）。

当 $Len$ 为 $3$，时，我们也可以直接枚举 $a$，乘积是 $a \times (a+1) \times (a+2)$，同样二分出最大的 $d$，长度固定为 $3$，就把答案直接加上最大的 $d$ 即可。

## AC code

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
struct node{
	int l,r;
}v[500];
int t;
long long n;
long long k=1;
long long a[21]={1,1,2,6,24,120,720,5040,40320,362880,3628800,39916800,479001600,6227020800,87178291200,1307674368000,20922789888000,355687428096000,6402373705728000,121645100408832000,2432902008176640000};
int cal(long long a,long long d,long long len){
	__int128 q=1;
	for(int i=0;i<len;i++){
		q*=(__int128)(a+i*d);
		if(q>(__int128)n)return 1;
	}
	return 0;
}
long long maxl(int a,int d){
    __int128 q=1;
    int len=0;
    int cur=a;
    while(true) {
        q*=(__int128)cur;
        if(q>(__int128)n) break;
        len++;
        cur+=d;
        if(len>30) break;
    }
    return len;
}
void solve(long long n){
	long long cnt=0;
	//len>=4
	for(long long a=1;a<=n/a/a/a;a++){
		long long lo=1,hi=1,dmax=0;
		while(cal(a,hi,4)==0)hi*=2;
		lo=hi/2;
		while(lo<=hi){
			long long mid=(lo+hi)/2;
			if(cal(a,mid,4)==0){dmax=mid;lo=mid+1;}
			else hi=mid-1;
		}
		for(long long d=1;d<=dmax;d++){
			__int128 q=(__int128)a*(a+d)*(a+2*d)*(a+3*d);
			cnt+=1;
			long long cur=a+4*d;
			while(true){
				q*=(__int128)cur;
				if(q>(__int128)n) break;
				cnt+=1;
				cur+=d;
			}
		}
	}
	//len=3
	for(long long a=1;;a++){
		long long p=a;
		if(p>n/(a+1))break;
		p*=(a+1);
		if(p>n/(a+2))break;
		p*=(a+2);
		if(p>n)break;
		long long lo=1,hi=1,dmax=0;
		while(cal(a,hi,3)==0)hi*=2;
		lo=hi/2;
		while(lo<=hi){
			long long mid=(lo+hi)/2;
			if(cal(a,mid,3)==0){dmax=mid;lo=mid+1;}
			else hi=mid-1;
		}
		cnt+=dmax;
	}
	cout<<cnt;
}
signed main(){
	cin>>n;
	solve(n);
	return 0;
}
```

---

### 题解 7：AT_abc480_e 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-10-18 20:33
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/h2fh2u13

我一定会变成区的。

这个时间复杂度非常的有力气。

---

我们一定不能变成区。

我们发现 $n$ 有 $10^{18}$，因为 $n$ 限制的是乘积，所以这并不大，感觉可以用枚举一类的做法。

首先枚举序列的第一个数。就算公差为 $0$（虽然题目中不支持这种情况），因为序列长度至少为 $3$，所以第一个数 $st \le 10^6$。这并不大，直接暴力枚举。

然后枚举序列的长度。根据我们惊人的直觉，我们发现 $20!$ 都已经超过了 $10^{18}$，这告诉我们序列长度卡到死也最大 $20$。事实上平均值比这个小很多。因此在枚举完 $st$ 后，再枚举一下长度 $len$。

然后考虑公差。公差越大，乘积越大，这是显然的，所以这具有单调性，选择二分。因为 $len$ 很小，所以 `check` 的时候直接暴力带入算乘积。因为公差有 $10^9$，容易乘爆，在乘之前应该先除一下判断。换句话说，判断 `x*y<=n` 应改为 `x<=n/y`，因为 `x*y` 这个语句可能吱声就爆 `long long` 了。

二分的时候可以稍微剪枝一下，压缩二分范围，比如长度为 $len$ 时最高公差为 $res$，那么长度为 $len+1$ 时公差的二分的范围就可以设置成 $[1,res]$ 了。

最后计算时间复杂度，$O(\sqrt{n} L^2 \log{\sqrt{n}})$，其中 $L = 20$，这能过我吃啊，都 $10^{10}$ 不止了。

但是你知道你这里算大了多少吗？$L$ 完全卡不到 $20$，取个 $st = 100$ 这么小的 $L$ 都只有 $9$ 左右了，不难想象在 $st$ 平均值为 $5 \times 10^5$ 的情况下 $L$ 会被压缩到多少。所以你精细地算一算是能过的，并且这个代码在输入 $1 \times 10^{18}$ 的时候甚至只会跑 500ms（在 AT 本地测试的结果）。

所以还是跑得很快的。

::::success[code && [submission](https://atcoder.jp/contests/abc480/submissions/80123110)]
```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
#define _i128 __int128
using namespace std;
LL S,Ans;
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
bool check(LL st,LL len,LL cha){
    //繁杂的 check 函数
    LL res=1,now=st;
    for(LL i=1;i<=len;i++,now+=cha){
        if(res>S/now)return 0;//防止乘爆
        res*=now;//做乘法（暴力判断是否可行）
        if(res>S)return 0;
    }
    return 1;//走到最后还 ok
}
int main(){
    S=read();
    for(LL st=1;st*st<=S/st;st++){
        //枚举第一个数字
        LL L=1,R=1e9;
        for(LL len=3;len<=20;len++){
            //枚举长度
            LL l=L,r=R,res=-1;//-1 表示这个公差已经行不通了
            while(l<=r){
                LL mid=(l+r)>>1;
                if(check(st,len,mid))res=mid,l=mid+1;
                else r=mid-1;
            }
            if(res<0)break;//不用跑了
            Ans+=res;
            L=1,R=res;//下次最高公差为 res，不用开那么大上限了
        }
    }
    cout<<Ans<<"\n";
    return 0;
}
```
::::

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 8：题解：AT_abc480_e [ABC480E] Product-Bounded Arithmetic Sequences

- 作者：lcliruiyan（UID 1337506）
- 发布时间：2026-10-19 15:33
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ndqg1ggp

[题目传送门](https://www.luogu.com.cn/problem/AT_abc480_e)

## 题目思路

我们都知道，一个等差数列有三个参数：项数 $len$、公差 $d$、首项 $a_1$。两个等差数列不同，等价于这三个参数中有至少一个不同。那么原题就变成了让我们求不同的三元组 $(len,d,a_1)$ 的个数，使得 $\prod_{i=0}^{len-1} a_1+i \times d \le n$。很明显我们应该枚举 $len$，因为在令 $d$ 和 $a_1$ 取最小值为 $1$ 时，需要计算的次数是最多的，而此时原式就等于 $len!$。由于阶乘的增长速度非常快，所以 $len$ 的枚举次数很少，大约为 $20$ 次。

接下来的 $d$ 和 $a_1$ 取值范围很大，所以只能选择其中上界较小的枚举。我们先尝试展开原式，容易观察到 $d$ 在展开式中是 $len-1$ 次的，而 $a_1$ 在展开式中是 $len$ 次的。如果粗略计算，忽略其他项，$d$ 的上界为 $n^{\frac{1}{len-1}}$，$a_1$ 的上界为 $n^{\frac{1}{len}}$。由于 $\frac{1}{len-1}>\frac{1}{len}$，$a_1$ 的上界远远小于 $d$ 的上界，所以应该枚举 $a_1$。将 $len$ 最小值为 $3$ 代入可得，$a_1$ 最大只能为大约 $10^6$，而 $d$ 最大值大约为 $10^9$，不能直接枚举。

$len$ 和 $a_1$ 的解决方法都找出来了，接下来再研究如何计算出符合条件的 $d$ 的个数。在原式中，$d$ 是满足单调性的，即若 $d=k$，$k$ 为正整数，且满足 $\prod_{i=0}^{len-1} a_1+i \times d \le n$，那么当 $d<k$ 时，该条件也一定满足。既然满足单调性，很容易就想到可以用二分求出来最大满足条件的 $d$，然后就能算出最终答案了。

总的时间复杂度为 $O(len \times a_1 \times \log d)$，$len$ 最大为 $20$，$a_1$ 最大为 $10^6$，$d$ 最大为 $10^9$，极限情况下理论上有 $5 \times 10^8$ 运算，但是由于上面估算时忽略了许多项，所以 $a_1$ 和 $d$ 实际的最大值应该更小，再加上时限为 $2$ 秒，可以通过此题。

::::success[正确代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n;
bool check(int len,int a,int d){
	__int128 ans=1;
	for(int i=1;i<=len;i++){
		ans*=(__int128)(a+(i-1)*d);
		if(ans>n)return false;
	}
	return true;
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n;
	int ans=0;
	for(int len=3;len<=20;len++){
		for(int a=1;;a++){
			__int128 mul=1;
			bool flag=false;
			for(int i=1;i<=len;i++){
				mul*=(__int128)(a+i-1);
				if(mul>(__int128)(n)){
					flag=true;
					break;
				}
			}
			if(flag)break;
			int l=0,r=1e9+1,mid;
			while(l+1<r){
				mid=(l+r)/2;
				if(check(len,a,mid))l=mid;
				else r=mid;
			}
			ans+=l;
		}
	}
	cout<<ans;
    return 0;
}
```
::::

---

### 题解 9：题解：AT_abc480_e [ABC480E] Product-Bounded Arithmetic Sequences

- 作者：NoctMote（UID 948249）
- 发布时间：2026-10-19 14:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2wtx08gv

### [$\color{red}{\text{my}}\color{blue}{\text{blog}}$](https://www.cnblogs.com/tkm2013/p/23356494)

### 简化题意

给定 $n$，求满足以下条件的等差数列个数：

- 长度至少为 $3$；
- 首项和公差均为正整数；
- 数列中所有项的乘积不超过 $n$。

### 题解

- 前置知识：二分。

等差数列的乘积增长非常快，项数稍大就会超过 $n$。事实上，当项数达到约 $19$ 时，$19!$ 就已经超过上限，因此可以枚举数列长度。

同时，首项也不能太大，否则乘积同样会迅速超过 $n$。于是考虑枚举等差数列的长度和首项。

对于固定的长度与首项，公差越大，乘积越大，具有单调性，因此可以二分公差，并暴力计算乘积是否超过 $n$。

时间复杂度：枚举的长度和首项数量，单次二分 $O(\log n)$，可以通过本题。

::::success[Code]

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n;
int get(int m,int a,int d){
	int ans=1;
	for(int i=1;i<=m;i++){// 暴力算
		if(ans>n/a)return n+1;	// 防止爆 long long
		ans*=a,a+=d;
	}
	return ans;
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n;
//	n=1e18;
	int ans=0;
	for(int cnt=3,fac=2;;cnt++){// 枚举项数
		fac*=cnt;
		if(fac>n)break;
		for(int a=1;get(cnt,a,1)<=n;a++){// 枚举首项
			int l=1,r=sqrt((double)n/a)+1;
			while(l+1<r){// 二分公差
				int mid=(l+r)>>1;
				if(get(cnt,a,mid)<=n)l=mid;
				else r=mid;
			}
			ans+=l;
		}
	}
	cout<<ans;
	return 0;
}
```

::::

---

### 题解 10：[ABC480E] 题解

- 作者：floatingdreams（UID 811437）
- 发布时间：2026-10-18 13:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ac54iihm

给定一个 $N$，求所有满足每项之积最多为 $N$ 的等差数列个数。

---

$1 \leq N \leq 10^{18}$，范围十分大，考虑其他特殊性质。

构造等差数列共有三要素：首项，公差，项数。

显然首项和公差的范围也会较大，**但是项数很关键**。

注意到要想满足条件且项数最多，肯定要每个数都要越小越好，所以首项为 $1$，公差也为 $1$ 时项数最多。

我们发现：

$$
\quad 19! = 121645100408832000 \le 10^{18}
$$

但是

$$
\quad 20! = 2432902008176640000 > 10^{18}
$$

所以项数不超过 $19$，这很关键，意味着我们**枚举项数**完全可以接受。

那么只剩下首项和公差了。

首先枚举首项，直到无法再增加，这没有问题。

这个时候我们发现，这个公差是具有单调性的，可以直接二分去找。

于是就结束了。注意 `long long` 即可。

::::info[record]
[link](https://atcoder.jp/contests/abc480/submissions/80140395)
::::

::::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
int lim=1;
long long n,ans;
bool check(int l,long long a,long long d){
    long long mul=1;
    for(int i=0;i<l;i++){
        long long x=a+i*d;
        if(mul>n/x) return false;
        mul*=x;
    }
    return true;
}
int main(){
    cin>>n;
    long long mul=1;
    for(int i=1;i<=19;i++){
        mul*=i;
        if(mul<=n) lim=i;
        else break;
    }
    for(int len=3;len<=lim;len++){
    	int j=1;
        while(true){
            if(!check(len,j,1)) break;
            long long l=1,r=1000000000ll,tmp=0;
            while(l<=r){
                long long mid=(l+r)>>1;
                if(check(len,j,mid)){
                    tmp=mid;
                    l=mid+1;
                } 
				else r=mid-1;
            }
            ans+=tmp;
            j++;
        }
    }
    cout<<ans;
    return 0;
}
```
::::

---

### 题解 11：AT_abc480_e

- 作者：Little_Cake_qwq（UID 1529169）
- 发布时间：2026-10-18 13:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/yh1jcv5p

比较简单的 e 吧。

由于公差 $d>0$，于是乎除首项 $a$ 以外的项都大于 $1$。那就是说明长度 $len$ 最大是 $\log n$ 级别的。

并且由于 $len>2$，所以 $a$ 最大是 $\sqrt[3]{n}$ 的。于是枚举 $a,len$，那就只剩 $d$ 了。

容易发现 $d$ 和序列乘积满足单调性，于是直接二分 $d$ 的最大值即可。时间复杂度 $O(\sqrt[3]{n}\log^3 n)$，显然跑不满。

---

