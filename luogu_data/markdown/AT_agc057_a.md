# AT_agc057_a [AGC057A] Antichain of Integer Strings

- 难度：提高+/省选−（difficulty=4）
- 标签：贪心, 分类讨论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc057_a

## 题目描述

对于由正整数组成的集合 $A$，如果满足以下条件，则称其为**好集合**：

- 对于任意不同的两个元素 $a, b \in A$，$a$ 的十进制表示的字符串不是 $b$ 的十进制表示的字符串的子串。

什么是子串？子串指的是连续的子序列。例如，`1`、`12`、`23` 是 `123` 的子串，但 `21` 和 `13` 不是 `123` 的子串。

给定正整数 $L, R$，请你求出由 $L$ 到 $R$ 之间的整数构成的好集合 $A$ 的最大可能元素个数。

有 $T$ 组测试数据，请分别输出每组的答案。

## 输入格式

输入通过标准输入给出，格式如下：

> $T$  
> $\text{case}_1$  
> $\vdots$  
> $\text{case}_T$

每组测试数据为一行，包含两个整数：

> $L$ $R$

## 输出格式

请输出 $T$ 行，第 $i$ 行输出第 $i$ 组测试数据的答案。

## 样例

### 样例输入 #1

```text
3
3 8
3 18
1 1000
```

### 样例输出 #1

```text
6
10
900
```

## 提示

### 数据范围

- $1 \leq T \leq 10^4$
- $1 \leq L \leq R \leq 10^9$

### 样例解释 1

对于前两组测试数据，例如，以下 $A$ 是元素个数最大的好集合：

- 第 1 组测试数据：$A = \{3,4,5,6,7,8\}$。
- 第 2 组测试数据：$A = \{3,4,6,8,9,10,11,12,15,17\}$。

由 ChatGPT 4.1 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：[AGC057A] Antichain of Integer Strings 题解

- 作者：QianRan_GG（UID 504479）
- 发布时间：2023-07-05 12:15
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/v7vmwj8z

## 解题思路
本题考虑贪心做法。

首先可以想到位数越小的数作为其他数的子串的概率越大，所以我们可以从较大的数开始考虑。

当 $l$ 和 $r$ 的位数相同时，显然在 $l$ 到 $r$ 中的任何数都不能作为其他在此区间的数的子串，因为其中任意两个不同的数位数相同，而它们不同说明至少有一位上的数字不同。

当 $l$ 和 $r$ 的位数不同时，又要分两类讨论。  
1.$r$ 的最高位为 $1$ 时，假设 $l=12,r=123456$，则大于 $23456$（$r$ 的后五位）的数都能被选，因为从 $100000$ 到 $r$，$r$ 的第二高位并没有轮完一轮 $1$ 到 $9$ 的轮回。  
同理，当 $r=1000001$ 时，大于 $10000$（$r$ 的前五位）的数都能被选。  
还有就是 $l=99999,r=110001$，$r$ 的前五位和后五位组成的数都比 $l$ 小，所以此时能选的数是 $l$ 到 $r$。

2.$r$ 的最高位大于 $1$ 时，此时已经经历了至少一次 $1$ 到 $9$ 的轮回，所以不能选比 $r$ 位数低的数，例如当 $r=234567$ 时能选的数是 $100000$ 到 $r$。

## AC 代码
```cpp
#include <cstdio>
#include <algorithm>
#define int long long
//保险一点开了long long
using namespace std;
int lg[15]; // 用于快速求出n位的最小数即10的n - 1次方
signed main()
{
	int t; scanf("%lld", &t);
	//预处理
	lg[1] = 1;
	for(int i = 2; i <= 12; ++ i)
		lg[i] = lg[i - 1] * 10;
	for(int i = 1; i <= t; ++ i)
	{
		int l, r;
		scanf("%lld%lld", &l, &r);
		int x = l, y = r, s1 = 0, s2 = 0; //s1是l的位数，s2是r的位数
		//求出位数
		while(x) s1 ++ , x /= 10;
		while(y) s2 ++ , y /= 10;
		if(s1 == s2) printf("%lld\n", r - l + 1); //位数相同时
		else
		{
			if(r / lg[s2] == 1) printf("%lld\n", r - max(r % lg[s2], max(r / 10, l - 1)));
			//r最高位是1时                              后s2 - 1位   前s2 - 1 位  l的值
			else printf("%lld\n", r - lg[s2] + 1);
		}
	}
}
```

---

### 题解 2：题解：AT_agc057_a [AGC057A] Antichain of Integer Strings

- 作者：Rotating_Lines（UID 1048371）
- 发布时间：2025-11-20 21:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vk4oyltx

# 题解

可以注意到用位数少的一定不优，因为其向外拓展的方式更多导致不能用的数也越多。所以我们肯定先选择位数最多的，然后考虑剩下的还有哪些可以选。假设 $r$ 的位数为 $k$，考虑 $[\max(10^{k-1},l),r]$ 都可以选。现在我们要处理位数更少的情况。考虑 $r$ 的最高位，如果大于 1 那么说明长度为 $k-1$ 的所有串已经全部被包含就不管了，否则就需要管。考虑 $r$ 对长度为 $k-1$ 的串的限制一定是一段前缀，于是找到右端点即可。

# 代码

```cpp
signed main(){
    for(int T = rd(); T--; pc('\n')){
        int l = rd(), r = rd();
        int x = 1; while(x * 10 <= r)x *= 10;
        if(x <= l)wt(r - l + 1);
        else{
            int s = r - x + 1; x /= 10;
            if(x * 20 > r)s += x * 10 - max(max(x, l - 1), max(r / 10, r - (x * 10))) - 1;
            wt(s);
        }
    }
    return 0;
}
```

---

### 题解 3：题解：AT_agc057_a [AGC057A] Antichain of Integer Strings

- 作者：zhangxy__hp（UID 591008）
- 发布时间：2025-01-04 09:34
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/628aup4u

记 $f(x)$ 为最小的大于 $x$ 的 $y$，使得 $x$ 是 $y$ 的子串。易得：

$$
f(x)=\min(10x,x+10^{|x|})
$$

其中 $|x|$ 表示 $x$ 的位数。

可以发现，$f(x)$ 为一个严格单调递增的函数。

考虑贪心策略，显然选小的数不如选大的数优，因为小的数更有可能成为别的数的子串。于是，我们要求的其实就是这样一个集合 $\mathbb{A}$，满足：

$$
\mathbb{A}=\{x\in[l,r]\mid f(x)>r\}
$$

因为 $f(x)$ 是严格单增的，因此二分即可。

```cpp
#include<bits/stdc++.h>
#define ll long long
#define il inline
#define read(x){\
	char ch;\
	int fu=1;\
	while(!isdigit(ch=getchar()))\
		fu-=(ch=='-')<<1;\
	x=ch&15;\
	while(isdigit(ch=getchar()))\
		x=(x<<1)+(x<<3)+(ch&15);\
	x*=fu;\
}
#define int ll
using namespace std;
namespace asbt{
namespace cplx{bool begin;}
const int pw10[]={
1,
10,
100,
1000,
10000,
100000,
1000000,
10000000,
100000000,
1000000000,
10000000000,
100000000000};
il int len(int x){
	int res=0;
	do{
		res++,x/=10;
	}while(x);
	return res;
}
il int f(int x){
	return min(x*10,x+pw10[len(x)]);
}
namespace cplx{
	bool end;
	il double usdmem(){return (&begin-&end)/1048576.0;}
}
signed main(){
//	for(int i=1;i<=33;i++){
//		cout<<i<<" "<<f(i)<<"\n";
//	}
	int T;
	read(T);
	while(T--){
		int l,r,L,R;
		read(l)read(r);
		L=l,R=r;
		while(l<r){
			int mid=(l+r)>>1;
			if(f(mid)>R){
				r=mid;
			}
			else{
				l=mid+1;
			}
		}
		printf("%d\n",R-l+1);
	}
	return 0;
}
}
signed main(){return asbt::main();}
```

---

### 题解 4：AGC057A

- 作者：MurataHimeko（UID 450290）
- 发布时间：2023-07-07 09:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4a1mq4if

如果两个不同的数位数相同，那么这两个数不可能存在包含关系。

当 $l$ 和 $r$ 位数相同时，输出 $r-l+1$。

忽略最高位，那么一个 $x+1$ 位的数可以对应到一个 $x$ 位的数。

不妨就只选位数最多的。

设 $z$ 为最大的小于 $r$ 的 $10$ 的幂。
那么答案为

$$r - z + 1 + (z - \max({\lfloor \frac{r}{10} \rfloor + 1, r - z + 1, l, \lfloor \frac{z}{10} \rfloor + 1}))$$

代码：

```cpp
signed main () { 
	io >> T;
	while(T--) {
		io >> l >> r;
		int lim = 1;
		while(lim * 10 <= r) {
			lim *= 10;
		}
		if(l >= lim) {
			io << r - l + 1 << "\n";
			continue;
		}
		if(r - lim + 1 >= lim) {
			io << r - lim + 1 << "\n";
			continue;
		}	
		int ans = r - lim + 1 + lim - max({r / 10 + 1, r - lim + 1, l, lim / 10 + 1});
		io << ans << "\n";
	}
}
```

---

### 题解 5：AT_agc057_a

- 作者：SMTwy（UID 280635）
- 发布时间：2022-10-27 14:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rfh6kew1

越是小的数，能组成的大的数就越多，选它的代价就越大。

肯定是从后往前先选大的数。

这题主要还是细节问题比较多。

如果 $l$ 和 $r$ 的位数一样，答案就是之间的所有数，因为位数一样，没有数可以组成或者被组成。

如果位数不一样，答案就是 $r$ 减去 $r$ 的位数。所有比这些小的数都会去组成它，不能再选。

只有一种特例是 $r$ 的开头位数是 $1$。这个时候它可能铺不满一个整的 $9$。下面有些小的数可以被选。

比如 $l$ 是 $35$。$r$ 是 $13789$。像 $7865$ 这些比 $3789$ 大的数都是可以选的。而如果 $r$ 是 $24097$。$r$ 从最高位的 $1$ 到 $2$ 可以走完一个整的 $9$。所以小的不能再选。


其实也就是减一下，再处理边界即可。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int mx=1000;
int T,l,r;
int pos[mx];
inline int get(int x){
    int ret=0;
    while(x){x/=10;ret++;}
    return ret;
}
void MYH(){
    scanf("%d",&T);
    while(T--){
        scanf("%d%d",&l,&r);
        int re1=get(l),re2=get(r);
        int ans=0;re1--;re2--;
        if(re1==re2)ans=r-l+1;
        else {
            int uo=1;
            for(int i=1;i<=re2;++i){uo*=10;}
            if(r/uo>1){
                ans=ans+r-uo+1;
            }
            else {
                int t=r-r/uo*uo;
                int tt=r-r/uo*uo;
                ans=ans+r-uo+1;
                int u1=uo/10;
                int u2=r/10;
                t=max(t,max(l,max(u2,u1)));
                ans=ans+uo-t;
                if(t==uo/10 || t==tt || t==u2)ans--;
            }
        }
        printf("%d\n",ans);
    }
}
int main(){
 //   freopen("1.in","r",stdin);
 //   freopen("1.out","w",stdout);
    MYH();
    return 0;
}
```

---

